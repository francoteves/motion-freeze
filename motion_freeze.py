```python
import cv2
import numpy as np
import mss

threshold = 10

with mss.mss() as sct:
    monitor = sct.monitors[1]

    last_frame = None
    frozen_frame = None

    while True:
        screenshot = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(screenshot, cv2.COLOR_BGRA2BGR)

        if last_frame is None:
            last_frame = frame
            frozen_frame = frame

        diff = cv2.absdiff(frame, last_frame)
        motion = np.mean(diff)

        if motion > threshold:
            frozen_frame = frame
            last_frame = frame

        cv2.imshow("Motion Freeze", frozen_frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

cv2.destroyAllWindows()
```
