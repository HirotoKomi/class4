import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # 画面に収まりやすいように取得画像を半分の大きさにリサイズする
    frame = cv2.resize(frame, (0,0), fx=0.5, fy=0.5)

    # B ,G,Rそれぞれの単色画像を作成する
    b_only = frame.copy()
    b_only[0:,:,[1,2]] = 0 # Green,Redを0にする

    g_only = frame.copy()
    g_only[:,:,[0,2]] = 0 # B,R を0にする

    r_only = frame.copy()
    r_only[:,:,[0,1]] = 0 # B,G を0にする

    # 横に連結（上段:元画像とR, 下段:G,B）
    top_row = cv2.hconcat([frame,r_only])
    bottom_row = cv2.hconcat([g_only,b_only])

    # 上段と下段を縦に連結して１つの画像にする
    combined = cv2.vconcat([top_row,bottom_row])

    # １つのウィンドウで表示
    cv2.imshow("RGB Channel in 1 Window", combined)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()