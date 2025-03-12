from jvi.gui.record_viewer import load_dir_records, FileRecord, RecordViewer


def main() -> None:
    folder = "/data/site-b/dates/n1/2023-12-28/image"

    rs = load_dir_records(folder)
    assert len(rs) > 0

    win = RecordViewer[FileRecord]("files://" + folder)
    win.set_records(rs)

    print("image number:", win.image_count())
    win.run()


if __name__ == "__main__":
    main()
