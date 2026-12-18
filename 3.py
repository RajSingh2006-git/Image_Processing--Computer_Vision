import cv2

# Read image
img1 = cv2.imread("/Users/rajsingh/Downloads/profile.jpeg",0)

# Check whether image loaded
if img1 is None:
    print("Image not found! Check file path.")
else:
    cv2.imshow("Colored Image", img1)

    print("Image loaded successfully:", img1.shape)

   
    
k = cv2.waitKey(0)

if k==ord("q"):
    cv2.destroyAllWindows()
    
    
elif k==ord("s"):
    cv2.imwrite("/Users/rajsingh/Downloads//output.png",img1)
    cv2.destroyAllWindows()