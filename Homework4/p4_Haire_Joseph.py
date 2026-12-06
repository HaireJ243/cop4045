import numpy as np
from image_blur import image_load, image_save, fmt_save_filename, img_blur

def img_miniature(img, blur_sizes):
    """Return a copy of img with the miniature effect.
        The image is cut into len(blur_sizes) horizontal slices of equal height.
        blur_sizes has one odd number per slice (from top to bottom):
        the size of the blurring grid for that slice (1 means no blurring).
        """

    (h, w, _) = img.shape
    result    = img.copy()
    n         = len(blur_sizes)

    for i in range(n):
        size = blur_sizes[i]
        if size > 1:
            blurred =img_blur(img, np.ones((size, size)))
            top     = h * i // n
            bottom  = h * (i + 1) // n
            result[top:bottom] = blurred[top:bottom]

    return result

def main():

    filename = "florida-keys-800-480.jpg"
    img      = image_load(filename)
    img2     = img_miniature(img, [13, 7, 3, 1, 3, 7, 13])
    saved_filename = fmt_save_filename(filename, "miniature")
    image_save(saved_filename, img2)
    print("Saved", saved_filename)

if __name__ == "__main__":
    main()
