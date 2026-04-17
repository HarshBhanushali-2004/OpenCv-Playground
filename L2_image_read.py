import os
import cv2

img_path = os.path.join('', 'data', 'ironmanheart.png')
img = cv2.imread(img_path)

cv2.imwrite(os.path.join('', 'data', 'img_out.png'), img)


cv2.imshow('ironmanheart.png', img)
cv2.waitKey(0)



cv2.destroyAllWindows()
