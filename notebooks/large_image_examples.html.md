# Using Large Image in Jupyter

The large_image library has some convenience features for use in Jupyter Notebooks and Jupyter Lab. Different features are available depending on whether your data files are local or on a Girder server.

## Installation

The large_image library has a variety of tile sources to support a wide range of file formats. Many of these depend on binary libraries. For linux systems, you can install these from python wheels via the `--find-links` option. For other operating systems, you will need to install different libraries depending on what tile sources you wish to use.

```rst
# This will install large_image, including all sources and many other options
!pip install large_image[all] --find-links https://girder.github.io/large_image_wheels
# For a smaller set of tile sources, you could also do:
# !pip install large_image[pil,rasterio,tifffile]

# For maximum capabilities in Jupyter, also install ipyleaflet so you can
# view zoomable images in the notebook
!pip install 'ipyleaflet>=0.19'

# If you are accessing files on a Girder server, it is useful to install girder_client
!pip install girder_client
```

```rst
<pre>
Looking in links: https://girder.github.io/large_image_wheels
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
Looking in links: https://girder.github.io/large\_image\_wheels
\end{sphinxVerbatim}

Looking in links: https://girder.github.io/large_image_wheels
```

## Using Local Files

When using large_image with local files, when you open a file, large_image returns a tile source. See [girder.github.io/large_image](https://girder.github.io/large_image) for documentation on what you can do with this.

First, we download a few files so we can use them locally.

```rst
# Get a few files so we can use them locally
!curl -L -C - -o TC_NG_SFBay_US_Geo_COG.tif https://data.kitware.com/api/v1/file/hashsum/sha512/5e56cdb8fb1a02615698a153862c10d5292b1ad42836a6e8bce5627e93a387dc0d3c9b6cfbd539796500bc2d3e23eafd07550f8c214e9348880bbbc6b3b0ea0c/download
!curl -L -C - -o TCGA-AA-A02O-11A-01-BS1.svs https://data.kitware.com/api/v1/file/hashsum/sha512/1b75a4ec911017aef5c885760a3c6575dacf5f8efb59fb0e011108dce85b1f4e97b8d358f3363c1f5ea6f1c3698f037554aec1620bbdd4cac54e3d5c9c1da1fd/download
```

```rst
<pre>
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 32.8M  100 32.8M    0     0   103M      0 --:--:-- --:--:-- --:--:--  103M
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 59.0M  100 59.0M    0     0  96.9M      0 --:--:-- --:--:-- --:--:-- 96.8M
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
  \% Total    \% Received \% Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 32.8M  100 32.8M    0     0   103M      0 --:--:-- --:--:-- --:--:--  103M
  \% Total    \% Received \% Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 59.0M  100 59.0M    0     0  96.9M      0 --:--:-- --:--:-- --:--:-- 96.8M
\end{sphinxVerbatim}

  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 32.8M  100 32.8M    0     0   103M      0 --:--:-- --:--:-- --:--:--  103M
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 59.0M  100 59.0M    0     0  96.9M      0 --:--:-- --:--:-- --:--:-- 96.8M
```

## Basic Use

The large_image library has a variety of tile sources that support a wide range of formats. In general, you don’t need to know the format of a file, you can just open it.

Every file has a common interface regardless of its format. The metadata gives a common summary of the data.

```rst
import large_image

ts = large_image.open('TCGA-AA-A02O-11A-01-BS1.svs')
# The thumbnail method returns a tuple with an image or numpy array and a mime type
ts.getThumbnail()[0]
```

```rst
```

```rst
# Every image's dimensions are in `sizeX` and `sizeY`.  If known, a variety of other information
# is provided.
ts.metadata
```

```rst
<pre>
{&#39;levels&#39;: 9,
 &#39;sizeX&#39;: 55988,
 &#39;sizeY&#39;: 16256,
 &#39;tileWidth&#39;: 256,
 &#39;tileHeight&#39;: 256,
 &#39;magnification&#39;: 20.0,
 &#39;mm_x&#39;: 0.0004991,
 &#39;mm_y&#39;: 0.0004991,
 &#39;dtype&#39;: &#39;uint8&#39;,
 &#39;bandCount&#39;: 4}
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
\{'levels': 9,
 'sizeX': 55988,
 'sizeY': 16256,
 'tileWidth': 256,
 'tileHeight': 256,
 'magnification': 20.0,
 'mm\_x': 0.0004991,
 'mm\_y': 0.0004991,
 'dtype': 'uint8',
 'bandCount': 4\}
\end{sphinxVerbatim}

{'levels': 9,
 'sizeX': 55988,
 'sizeY': 16256,
 'tileWidth': 256,
 'tileHeight': 256,
 'magnification': 20.0,
 'mm_x': 0.0004991,
 'mm_y': 0.0004991,
 'dtype': 'uint8',
 'bandCount': 4}
```

If you have ipyleaflet installed and are using JupyterLab, you can ask the system to proxy requests to an internal tile server that allows you to view the image in a zoomable viewer. There are more options depending on your Jupyter configuration and whether it is running locally or remotely.
<br/>
Some environments need different proxy options, like Google CoLab. The system will attempt to determine the correct proxy values by default. If you needed to, you could ask JupyterLab to locally proxy an internal tile server. As an example:
<br/>

`large_image.tilesource.jupyter.IPyLeafletMixin.JUPYTER_PROXY = True`

If ipyleaflet isn’t installed, inspecting a tile source will just show the thumbnail.

```rst
# Look at our tile source
ts
```

By default in the Jupyter notebook environment, images are opened with PNG encoding so that areas outside the image bounds are transparent. You may chose to specify a different encoding when opening the image. Applicable options include ‘JPEG’, ‘PNG’, ‘TIFF’, and ‘TILED’. Opening this image with ‘JPEG’ encoding may result in black borders outside of the image bounds.

```rst
large_image.open('TCGA-AA-A02O-11A-01-BS1.svs', encoding='JPEG')
```

The IPyLeaflet map uses a bottom-up y, x coordinate system, not the top-down x, y coordinate system most image system use. The rationale is that this is appropriate for geospatial maps with latitude and longitude, but it doesn’t carry over to pixel coordinates very well. There are some convenience functions to convert coordinates.

```rst
import ipyleaflet

# Get a reference to the IPyLeaflet Map
map = ts.iplmap
# to_map converts pixel coordinates to IPyLeaflet map coordinates.
# draw a rectangle that is wider than tall.
rectangle = ipyleaflet.Rectangle(bounds=(ts.to_map((0, 0)), ts.to_map((10000, 5000))))
map.add(rectangle)
# draw another rectangle that is the size of the whole image.
rectangle = ipyleaflet.Rectangle(bounds=(ts.to_map((0, 0)), ts.to_map((ts.sizeX, ts.sizeY))))
map.add(rectangle)
# show the map
map
```

## Geospatial Sources

For geospatial sources, the default viewer shows the image in context on a world map. By default in the Jupyter notebook environment, geospatial images are opened with a projection of ‘EPSG:3857’.

```rst
geots = large_image.open('TC_NG_SFBay_US_Geo_COG.tif')
geots
```

To view the image in pixel coordinates without the map layer below, open the file with a projection of None.

```rst
large_image.open('TC_NG_SFBay_US_Geo_COG.tif', projection=None)
```

Geospatial sources have additional metadata and thumbnails.

```rst
geots.metadata
```

```rst
<pre>
{&#39;levels&#39;: 15,
 &#39;sizeX&#39;: 4194304,
 &#39;sizeY&#39;: 4194304,
 &#39;tileWidth&#39;: 256,
 &#39;tileHeight&#39;: 256,
 &#39;magnification&#39;: None,
 &#39;mm_x&#39;: 1381.876143450579,
 &#39;mm_y&#39;: 1381.876143450579,
 &#39;dtype&#39;: &#39;uint8&#39;,
 &#39;bandCount&#39;: 3,
 &#39;geospatial&#39;: True,
 &#39;sourceLevels&#39;: 6,
 &#39;sourceSizeX&#39;: 4323,
 &#39;sourceSizeY&#39;: 4323,
 &#39;bounds&#39;: {&#39;ll&#39;: {&#39;x&#39;: -13660993.43811085, &#39;y&#39;: 4502326.297712617},
  &#39;ul&#39;: {&#39;x&#39;: -13660993.43811085, &#39;y&#39;: 4586806.951318035},
  &#39;lr&#39;: {&#39;x&#39;: -13594198.136883384, &#39;y&#39;: 4502326.297712617},
  &#39;ur&#39;: {&#39;x&#39;: -13594198.136883384, &#39;y&#39;: 4586806.951318035},
  &#39;srs&#39;: &#39;epsg:3857&#39;,
  &#39;xmin&#39;: -13660993.43811085,
  &#39;xmax&#39;: -13594198.136883384,
  &#39;ymin&#39;: 4502326.297712617,
  &#39;ymax&#39;: 4586806.951318035},
 &#39;projection&#39;: &#39;epsg:3857&#39;,
 &#39;sourceBounds&#39;: {&#39;ll&#39;: {&#39;x&#39;: -122.71879201711467, &#39;y&#39;: 37.45219874192699},
  &#39;ul&#39;: {&#39;x&#39;: -122.71879201711467, &#39;y&#39;: 38.052231141926995},
  &#39;lr&#39;: {&#39;x&#39;: -122.11875961711466, &#39;y&#39;: 37.45219874192699},
  &#39;ur&#39;: {&#39;x&#39;: -122.11875961711466, &#39;y&#39;: 38.052231141926995},
  &#39;srs&#39;: &#39;+proj=longlat +datum=WGS84 +no_defs&#39;,
  &#39;xmin&#39;: -122.71879201711467,
  &#39;xmax&#39;: -122.11875961711466,
  &#39;ymin&#39;: 37.45219874192699,
  &#39;ymax&#39;: 38.052231141926995},
 &#39;bands&#39;: {1: {&#39;min&#39;: 5.0,
   &#39;max&#39;: 255.0,
   &#39;mean&#39;: 56.164648651261,
   &#39;stdev&#39;: 45.505628098154,
   &#39;interpretation&#39;: &#39;red&#39;},
  2: {&#39;min&#39;: 2.0,
   &#39;max&#39;: 255.0,
   &#39;mean&#39;: 61.590676043792,
   &#39;stdev&#39;: 35.532493975171,
   &#39;interpretation&#39;: &#39;green&#39;},
  3: {&#39;min&#39;: 1.0,
   &#39;max&#39;: 255.0,
   &#39;mean&#39;: 47.00898008224,
   &#39;stdev&#39;: 29.470217162239,
   &#39;interpretation&#39;: &#39;blue&#39;}}}
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
\{'levels': 15,
 'sizeX': 4194304,
 'sizeY': 4194304,
 'tileWidth': 256,
 'tileHeight': 256,
 'magnification': None,
 'mm\_x': 1381.876143450579,
 'mm\_y': 1381.876143450579,
 'dtype': 'uint8',
 'bandCount': 3,
 'geospatial': True,
 'sourceLevels': 6,
 'sourceSizeX': 4323,
 'sourceSizeY': 4323,
 'bounds': \{'ll': \{'x': -13660993.43811085, 'y': 4502326.297712617\},
  'ul': \{'x': -13660993.43811085, 'y': 4586806.951318035\},
  'lr': \{'x': -13594198.136883384, 'y': 4502326.297712617\},
  'ur': \{'x': -13594198.136883384, 'y': 4586806.951318035\},
  'srs': 'epsg:3857',
  'xmin': -13660993.43811085,
  'xmax': -13594198.136883384,
  'ymin': 4502326.297712617,
  'ymax': 4586806.951318035\},
 'projection': 'epsg:3857',
 'sourceBounds': \{'ll': \{'x': -122.71879201711467, 'y': 37.45219874192699\},
  'ul': \{'x': -122.71879201711467, 'y': 38.052231141926995\},
  'lr': \{'x': -122.11875961711466, 'y': 37.45219874192699\},
  'ur': \{'x': -122.11875961711466, 'y': 38.052231141926995\},
  'srs': '+proj=longlat +datum=WGS84 +no\_defs',
  'xmin': -122.71879201711467,
  'xmax': -122.11875961711466,
  'ymin': 37.45219874192699,
  'ymax': 38.052231141926995\},
 'bands': \{1: \{'min': 5.0,
   'max': 255.0,
   'mean': 56.164648651261,
   'stdev': 45.505628098154,
   'interpretation': 'red'\},
  2: \{'min': 2.0,
   'max': 255.0,
   'mean': 61.590676043792,
   'stdev': 35.532493975171,
   'interpretation': 'green'\},
  3: \{'min': 1.0,
   'max': 255.0,
   'mean': 47.00898008224,
   'stdev': 29.470217162239,
   'interpretation': 'blue'\}\}\}
\end{sphinxVerbatim}

{'levels': 15,
 'sizeX': 4194304,
 'sizeY': 4194304,
 'tileWidth': 256,
 'tileHeight': 256,
 'magnification': None,
 'mm_x': 1381.876143450579,
 'mm_y': 1381.876143450579,
 'dtype': 'uint8',
 'bandCount': 3,
 'geospatial': True,
 'sourceLevels': 6,
 'sourceSizeX': 4323,
 'sourceSizeY': 4323,
 'bounds': {'ll': {'x': -13660993.43811085, 'y': 4502326.297712617},
  'ul': {'x': -13660993.43811085, 'y': 4586806.951318035},
  'lr': {'x': -13594198.136883384, 'y': 4502326.297712617},
  'ur': {'x': -13594198.136883384, 'y': 4586806.951318035},
  'srs': 'epsg:3857',
  'xmin': -13660993.43811085,
  'xmax': -13594198.136883384,
  'ymin': 4502326.297712617,
  'ymax': 4586806.951318035},
 'projection': 'epsg:3857',
 'sourceBounds': {'ll': {'x': -122.71879201711467, 'y': 37.45219874192699},
  'ul': {'x': -122.71879201711467, 'y': 38.052231141926995},
  'lr': {'x': -122.11875961711466, 'y': 37.45219874192699},
  'ur': {'x': -122.11875961711466, 'y': 38.052231141926995},
  'srs': '+proj=longlat +datum=WGS84 +no_defs',
  'xmin': -122.71879201711467,
  'xmax': -122.11875961711466,
  'ymin': 37.45219874192699,
  'ymax': 38.052231141926995},
 'bands': {1: {'min': 5.0,
   'max': 255.0,
   'mean': 56.164648651261,
   'stdev': 45.505628098154,
   'interpretation': 'red'},
  2: {'min': 2.0,
   'max': 255.0,
   'mean': 61.590676043792,
   'stdev': 35.532493975171,
   'interpretation': 'green'},
  3: {'min': 1.0,
   'max': 255.0,
   'mean': 47.00898008224,
   'stdev': 29.470217162239,
   'interpretation': 'blue'}}}
```

```rst
geots.getThumbnail()[0]
```

```rst
```

To get a specific region of a geospatial image, you can specify region bounds with projection coordinates. The projection is passed to the region’s `units` argument as a string. If `units` is `'projection'`, the source’s default projection will be used. If `units` starts with `'proj4:'` or `'epsg:'` (case-insensitive), the projection interpreted from that string will be used. In the following example, we use `'EPSG:4326'` and specify the region with latitude and longitude values.

```rst
region, mimetype = geots.getRegion(
    region=dict(
        top=37.85, bottom=37.78,
        left=-122.43, right=-122.53,
        units='EPSG:4326',
    ),
)
region
```

```rst
```

You can also specify a region with a single corner point and distances for width and height:

```rst
region, mimetype = geots.getRegion(
    region=dict(
        top=37.85, left=-122.43, units='EPSG:4326',
        width=5, height=6, unitsWH='kilometers',
    ),
)
region
```

```rst
```

## Girder Server Sources

You can use files on a Girder server by just download them and using them locally. However, you can use girder client to access files more conveniently. If the Girder server doesn’t have the large_image plugin installed on it, this can still be useful – functionally, this pulls the file and provides a local tile server, so some of this requires the same proxy setup as a local file.

`large_image.tilesource.jupyter.Map` is a convenience class that can use a variety of remote sources.

**(1)** We can get a source from girder via item or file id

```rst
import girder_client

gc1 = girder_client.GirderClient(apiUrl='https://data.kitware.com/api/v1')
# If you need to authenticate, an easy way is to ask directly
# gc.authenticate(interactive=True)
# but you could also use an API token or a variety of other methods.

# We can ask for the image by item or file id
map1 = large_image.tilesource.jupyter.Map(gc=gc1, id='57b345d28d777f126827dc28')
map1
```

**(2)** We could use a resource path instead of an id

```rst
map2 = large_image.tilesource.jupyter.Map(gc=gc1, resource='/collection/HistomicsTK/CI and tox Test Data/large_image test files/Huron.Image2_JPEG2K.tif')
map2
```

```rst
# You can get an id of an item using pure girder client calls, too.  For instance, internally, the
# id is fetched from the resource path and then used.
resourceFromMap2 = '/collection/HistomicsTK/CI and tox Test Data/large_image test files/Huron.Image2_JPEG2K.tif'
idOfResource = gc1.get('resource/lookup', parameters={'path': resourceFromMap2})['_id']
idOfResource
```

```rst
<pre>
&#39;5818e9418d777f10f26ee443&#39;
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
'5818e9418d777f10f26ee443'
\end{sphinxVerbatim}

'5818e9418d777f10f26ee443'
```

**(3)** We can use a girder server that has the large_image plugin enabled. This lets us do more than just look at the image.

```rst
gc2 = girder_client.GirderClient(apiUrl='https://demo.kitware.com/histomicstk/api/v1')

resourcePath = '/collection/Crowd Source Paper/All slides/TCGA-A1-A0SP-01Z-00-DX1.20D689C6-EFA5-4694-BE76-24475A89ACC0.svs'
map3 = large_image.tilesource.jupyter.Map(gc=gc2, resource=resourcePath)
map3
```

```rst
# We can check the metadata
map3.metadata
```

```rst
<pre>
{&#39;dtype&#39;: &#39;uint8&#39;,
 &#39;levels&#39;: 10,
 &#39;magnification&#39;: 40.0,
 &#39;mm_x&#39;: 0.0002521,
 &#39;mm_y&#39;: 0.0002521,
 &#39;sizeX&#39;: 109434,
 &#39;sizeY&#39;: 90504,
 &#39;tileHeight&#39;: 256,
 &#39;tileWidth&#39;: 256}
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
\{'dtype': 'uint8',
 'levels': 10,
 'magnification': 40.0,
 'mm\_x': 0.0002521,
 'mm\_y': 0.0002521,
 'sizeX': 109434,
 'sizeY': 90504,
 'tileHeight': 256,
 'tileWidth': 256\}
\end{sphinxVerbatim}

{'dtype': 'uint8',
 'levels': 10,
 'magnification': 40.0,
 'mm_x': 0.0002521,
 'mm_y': 0.0002521,
 'sizeX': 109434,
 'sizeY': 90504,
 'tileHeight': 256,
 'tileWidth': 256}
```

We can get data as a numpy array.

```rst
import pickle

pickle.loads(gc2.get(f'item/{map3.id}/tiles/region', parameters={'encoding': 'pickle', 'width': 100, 'height': 100},  jsonResp=False).content)
```

```rst
<pre>
array([[[240, 242, 241, 255],
        [240, 242, 241, 255],
        [241, 242, 242, 255],
        ...,
        [238, 240, 239, 253],
        [239, 241, 240, 255],
        [239, 241, 240, 255]],

       [[240, 241, 240, 255],
        [239, 241, 240, 255],
        [240, 241, 240, 255],
        ...,
        [237, 238, 238, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       [[239, 241, 240, 255],
        [239, 241, 240, 255],
        [239, 241, 240, 255],
        ...,
        [236, 238, 237, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       ...,

       [[240, 241, 241, 255],
        [240, 241, 241, 255],
        [240, 241, 241, 255],
        ...,
        [239, 240, 239, 253],
        [240, 241, 240, 255],
        [239, 241, 240, 255]],

       [[241, 243, 242, 255],
        [241, 242, 242, 255],
        [241, 242, 242, 255],
        ...,
        [238, 241, 240, 253],
        [239, 242, 241, 255],
        [239, 241, 241, 255]],

       [[237, 239, 240, 253],
        [237, 240, 240, 253],
        [236, 239, 239, 253],
        ...,
        [234, 237, 238, 251],
        [234, 237, 237, 253],
        [235, 238, 238, 253]]], dtype=uint8)
</pre>

\begin{sphinxVerbatim}[commandchars=\\\{\}]
array([[[240, 242, 241, 255],
        [240, 242, 241, 255],
        [241, 242, 242, 255],
        {\ldots},
        [238, 240, 239, 253],
        [239, 241, 240, 255],
        [239, 241, 240, 255]],

       [[240, 241, 240, 255],
        [239, 241, 240, 255],
        [240, 241, 240, 255],
        {\ldots},
        [237, 238, 238, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       [[239, 241, 240, 255],
        [239, 241, 240, 255],
        [239, 241, 240, 255],
        {\ldots},
        [236, 238, 237, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       {\ldots},

       [[240, 241, 241, 255],
        [240, 241, 241, 255],
        [240, 241, 241, 255],
        {\ldots},
        [239, 240, 239, 253],
        [240, 241, 240, 255],
        [239, 241, 240, 255]],

       [[241, 243, 242, 255],
        [241, 242, 242, 255],
        [241, 242, 242, 255],
        {\ldots},
        [238, 241, 240, 253],
        [239, 242, 241, 255],
        [239, 241, 241, 255]],

       [[237, 239, 240, 253],
        [237, 240, 240, 253],
        [236, 239, 239, 253],
        {\ldots},
        [234, 237, 238, 251],
        [234, 237, 237, 253],
        [235, 238, 238, 253]]], dtype=uint8)
\end{sphinxVerbatim}

array([[[240, 242, 241, 255],
        [240, 242, 241, 255],
        [241, 242, 242, 255],
        ...,
        [238, 240, 239, 253],
        [239, 241, 240, 255],
        [239, 241, 240, 255]],

       [[240, 241, 240, 255],
        [239, 241, 240, 255],
        [240, 241, 240, 255],
        ...,
        [237, 238, 238, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       [[239, 241, 240, 255],
        [239, 241, 240, 255],
        [239, 241, 240, 255],
        ...,
        [236, 238, 237, 253],
        [237, 239, 238, 255],
        [237, 239, 238, 255]],

       ...,

       [[240, 241, 241, 255],
        [240, 241, 241, 255],
        [240, 241, 241, 255],
        ...,
        [239, 240, 239, 253],
        [240, 241, 240, 255],
        [239, 241, 240, 255]],

       [[241, 243, 242, 255],
        [241, 242, 242, 255],
        [241, 242, 242, 255],
        ...,
        [238, 241, 240, 253],
        [239, 242, 241, 255],
        [239, 241, 241, 255]],

       [[237, 239, 240, 253],
        [237, 240, 240, 253],
        [236, 239, 239, 253],
        ...,
        [234, 237, 238, 251],
        [234, 237, 237, 253],
        [235, 238, 238, 253]]], dtype=uint8)
```

**(4)** From a metadata dictionary and a url. Any slippy-map style tile server could be used.

```rst
# There can be additional items in the metadata, but this is minimum required.
remoteMetadata = {
  'levels': 10,
  'sizeX': 95758,
  'sizeY': 76873,
  'tileHeight': 256,
  'tileWidth': 256,
}
remoteUrl = 'https://demo.kitware.com/histomicstk/api/v1/item/5bbdeec6e629140048d01bb9/tiles/zxy/{z}/{x}/{y}?encoding=PNG'

map4 = large_image.tilesource.jupyter.Map(metadata=remoteMetadata, url=remoteUrl)
map4
```
