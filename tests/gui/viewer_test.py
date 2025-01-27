from jvi.geo.size2d import Size
from jvi.gui.image_win import PolylinesWin
from jvi.image.image_nda import ImageNda
from tests.consts import BLACK_FLOWER_PATH


def main() -> None:

    image = ImageNda.load(BLACK_FLOWER_PATH)
    win = PolylinesWin("win1", Size(640, 640))
    win.set_background(image)

    win.run()


if __name__ == "__main__":
    main()
