"""Build the encoder download from its four self-contained source files."""

from pathlib import Path
import zipfile


def main():
    """Write a reproducible applet package and verify each archived source file."""
    root = Path(__file__).resolve().parents[1] / "examples" / "applets"
    for applet_id, script in [("matric-plugin-encoder", "encoder.js"), ("matric-plugin-encoder-touch", "touch-encoder.js")]:
        package(root, applet_id, script)


def package(root, applet_id, script):
    """Keep each encoder download self-contained and byte-identical to its source."""
    source = root / applet_id
    destination = root / (applet_id + ".mapl")
    names = ["manifest.json", "applet.html", "applet.js", script]
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in names:
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (source / name).read_bytes())
    with zipfile.ZipFile(destination) as archive:
        assert archive.testzip() is None
        assert sorted(archive.namelist()) == sorted(names)
        for name in names:
            assert archive.read(name) == (source / name).read_bytes()
    print(destination)


if __name__ == "__main__":
    main()
