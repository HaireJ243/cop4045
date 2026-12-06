import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as anim

def image_load(filename):
    return plt.imread(filename)

# A) convert color to black and white

def convert_bw(img):
    """Return the B/W version of img: every pixel becomes [a, a, a],
        where a is the average of its red, green and blue values."""
    avg = img.mean(axis = 2)                # shape (H, w): avg 3 colors
    avg = avg.astype(np.uint8)              # back to uint8
    return np.dstack((avg, avg, avg))       # repeat for shape (H, w, 3)

# B

def image_gen(file1, steps = 30):
    """Generator for image arrays."""

    img1 = image_load(file1) # original
    img2 = convert_bw(img1)  # black and white

    svals = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svals]

    while True:
        for img in images:
            yield img

# C

fig    = plt.figure()
im     = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation = 'none', animated = True)
imggen = image_gen("florida-keys-800-480.jpg", steps = 30)

def updatefig(*args):

    img_array = next(imggen)
    im.set_array(img_array)
    return (im,)

ani = anim.FuncAnimation(fig, updatefig, interval = 60, blit = False)
plt.title("Fade to black and white")
plt.show()