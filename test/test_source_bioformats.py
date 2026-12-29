import pytest

import large_image

from . import utilities
from .datastore import datastore


def testTilesFromBioformats():
    import large_image_source_bioformats

    imagePath = datastore.fetch('HENormalN801.czi')
    source = large_image_source_bioformats.open(imagePath)
    tileMetadata = source.getMetadata()

    assert tileMetadata['tileWidth'] == 1024
    assert tileMetadata['tileHeight'] == 1024
    assert tileMetadata['sizeX'] == 50577
    assert tileMetadata['sizeY'] == 17417
    assert tileMetadata['levels'] == 7
    # assert tileMetadata['magnification'] == pytest.approx(20, 1)
    utilities.checkTilesZXY(source, tileMetadata)


def testInternalMetadata():
    import large_image_source_bioformats

    imagePath = datastore.fetch('HENormalN801.czi')
    source = large_image_source_bioformats.open(imagePath)
    metadata = source.getInternalMetadata()
    assert 'sizeColorPlanes' in metadata


def testBioformatsJarVersion():
    import large_image_source_bioformats

    assert '.' in large_image_source_bioformats._getBioformatsVersion()


def testBioformatsDicomMonochome1():
    import large_image_source_bioformats

    imagePath = datastore.fetch('monochrome1.dcm')
    source = large_image_source_bioformats.open(imagePath)
    img, _ = source.getRegion(format=large_image.constants.TILE_FORMAT_NUMPY)
    assert img[255, 191, 0] == 618


@pytest.mark.parametrize(('version', 'expected'), [
    ('1.8.0_402', 8),
    ('17.0.9', 17),
    ('24', 24),
    ('25.0.5.1', 25),
    (None, None),
])
def testBioformatsNativeAccess(tmp_path, monkeypatch, version, expected):
    import large_image_source_bioformats

    locate = pytest.importorskip('javabridge.locate')
    libjvm = tmp_path / 'lib' / 'server' / 'libjvm.so'
    if version:
        (tmp_path / 'release').write_text(
            f'IMPLEMENTOR="Test"\nJAVA_VERSION="{version}"\n')
    monkeypatch.setattr(locate, 'find_jre_bin_jdk_so', lambda: ('', str(libjvm)))
    monkeypatch.delenv('JAVA_TOOL_OPTIONS', raising=False)
    monkeypatch.delenv('_JAVA_OPTIONS', raising=False)
    assert large_image_source_bioformats._getJavaVersion() == expected
    logger = large_image.config.getLogger()
    native = '--enable-native-access=ALL-UNNAMED'
    args = large_image_source_bioformats._defaultJvmArgs(logger)
    assert (native in args) == bool(expected and expected >= 24)
    assert '-XX:+UseG1GC' in args
    monkeypatch.setenv('JAVA_TOOL_OPTIONS', '-XX:+UseSerialGC')
    args = large_image_source_bioformats._defaultJvmArgs(logger)
    assert (native in args) == bool(expected and expected >= 24)
    assert '-XX:+UseG1GC' not in args
