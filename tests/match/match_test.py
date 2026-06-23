from pathlib import Path

from jvi.image.trace import close_all_windows, trace_image
from jvi.match.match import *


def demo2() -> None:
    files = sorted(Path("../../assets/images").glob("*.jpg"))

    print(files)

    rect = Rect.new(0.0625, 0.03333333333333333, 0.875, 0.9333333333333333)
    tiles = list(rect.to_tiles(5, 3))

    matcher = ImageMatcher()

    for i in range(len(files) - 1):
        im1 = ImageNda.load(str(files[i]))
        im2 = ImageNda.load(str(files[i + 1]))

        print("#%d" % i, str(files[i]), str(files[i + 1]))
        # print('match_img:', match_img.shape)
        dists = matcher.match_tiles(im1, im2, tiles)
        dists = sorted(dists)
        mid = dists[len(dists) // 2]
        print("  dists:", dists)
        print("  mid:", mid)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


def show_demo3() -> None:
    files = sorted(Path("../../assets/images").glob("*.jpg"))
    params = ImageMatchParams(256, 10, 0.7, Size.new(640, 360))
    matcher = ImageMatcher(params)

    for i in range(len(files) - 1):
        im1 = ImageNda.load(files[i])
        im2 = ImageNda.load(files[i + 1])

        print("#%d" % i, str(files[i]), str(files[i + 1]))
        im_match = ImageNda.new_as(im2)
        d = matcher.match(im1, im2, im_match)
        print("  d:", d)
        trace_image(im_match, auto_close=False)
        # cv2.imwrite('/data/site-b/demo/match/%d.jpg' % i, match_img)
    close_all_windows()


if __name__ == "__main__":
    show_demo3()
