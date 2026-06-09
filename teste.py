import cv2
import mediapipe as mp
import numpy as np
import time
from pathlib import Path

fall_start_time=None
prev_angle = None
prev_time = None
prev_center = None
still_start_time = None

MODEL_PATH = Path(__file__).with_name("pose_landmarker_full.task").as_posix()

BaseOptions = mp.tasks.BaseOptions
PoseLandmarker = mp.tasks.vision.PoseLandmarker
PoseLandmarkerOptions = mp.tasks.vision.PoseLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = PoseLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=VisionRunningMode.VIDEO,
    num_poses=1
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("Nao foi possivel abrir a camara. Verifica as permissoes da camara no macOS.")

start_time = time.time()

with PoseLandmarker.create_from_options(options) as landmarker:

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp_ms = int((time.time() - start_time) * 1000)

        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        text = "A analisar..."
        color = (255, 255, 255)
        angle = 0
        movement = 0

        if result.pose_landmarks:
            pose = result.pose_landmarks[0]

            # pontos importantes
            left_shoulder = pose[11]
            right_shoulder = pose[12]
            left_hip = pose[23]
            right_hip = pose[24]

            # converter
            ls = (int(left_shoulder.x * w), int(left_shoulder.y * h))
            rs = (int(right_shoulder.x * w), int(right_shoulder.y * h))
            lh = (int(left_hip.x * w), int(left_hip.y * h))
            rh = (int(right_hip.x * w), int(right_hip.y * h))
            
            sx = (left_shoulder.x + right_shoulder.x) / 2
            sy = (left_shoulder.y + right_shoulder.y) / 2
            hx = (left_hip.x + right_hip.x) / 2
            hy = (left_hip.y + right_hip.y) / 2

            #vetor tronco
            dx = sx - hx
            dy = sy - hy

            # 0º = vertical
            # 90º = horizontal
            angle = np.degrees(np.arctan2(abs(dx), abs(dy)))

            # corpo invertido
            inverted = dy > 0

            current_time = time.time()
            angle_speed = 0 

            if prev_angle is not None and prev_time is not None:
                dt = current_time - prev_time
                if dt > 0:
                    angle_speed = abs(angle - prev_angle) / dt

            prev_angle = angle
            prev_time = current_time

            body_horizontal = angle > 60

            #condicoes de queda
            fast_movement = angle_speed > 80
            fall_condition = body_horizontal or inverted

            # desenhar
            points = {
				11: "Ombro Esq",
				12: "Ombro Dir",
				23: "Anca Esq",
				24: "Anca Dir"
            }
			

            for idx, name in points.items():

                landmark = pose[idx]
                x = int(landmark.x * w)
                y = int(landmark.y * h)

                # ponto
                cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)

                # texto
                cv2.putText(frame, name, (x + 10, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.5, (255, 255, 255), 2)

            # linha corpo (ombros → ancas)
            center_shoulder = ((ls[0]+rs[0])//2, (ls[1]+rs[1])//2)
            center_hip = ((lh[0]+rh[0])//2, (lh[1]+rh[1])//2)

            cv2.line(frame, center_shoulder, center_hip, (255, 0, 0), 3)

            # centro geral do tronco
            body_center = (
                (center_shoulder[0] + center_hip[0]) / 2,
                (center_shoulder[1] + center_hip[1]) / 2
            )

            movement = 0

            if prev_center is not None:
                movement = np.linalg.norm(np.array(body_center) - np.array(prev_center))

            prev_center = body_center

            # quanto menor, mais parado
            is_still = movement < 8
            
            #logica de queda
            if fall_condition:

                if fall_start_time is None:
                    fall_start_time = time.time()

                # verificar se está parado
                if is_still:
                    if still_start_time is None:
                        still_start_time = time.time()
                else:
                    still_start_time = None

                fall_elapsed = time.time() - fall_start_time
                still_elapsed = 0 if still_start_time is None else time.time() - still_start_time

                if fall_elapsed > 1 and still_elapsed > 2:
                    text = "QUEDA DETETADA - IMOVEL!"
                    color = (0, 0, 255)

                elif fast_movement:
                    text = "Movimento brusco / possivel queda..."
                    color = (0, 165, 255)

                else:
                    text = "Possivel queda..."
                    color = (0, 165, 255)

            else:
                fall_start_time = None
                still_start_time = None
                text = "Normal"
                color = (0, 255, 0)

            

        cv2.putText(frame, f"{text} | ang:{int(angle)} | mov:{int(movement)}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8, color, 2)
        cv2.imshow("Pose Skeleton", frame)
        

        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()
