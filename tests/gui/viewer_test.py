from jvi.geo.size2d import Size, SIZE_HD
from jvi.gui.image_win import PolylinesWin
from jvi.image.image_nda import ImageNda
from tests.consts import BLACK_FLOWER_PATH


def main() -> None:
    file = "/data/site-c/dates/2024-11-08/image/1_0_14-57-20.003.jpg"
    # file = BLACK_FLOWER_PATH
    image = ImageNda.load(file)
    win = PolylinesWin("win1", SIZE_HD)
    win.set_background(image)

    win.run()


if __name__ == "__main__":
    main()
