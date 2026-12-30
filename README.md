# Distance-over-sphere
When traveling great distances, the curvature of the earth has to considered when calculating the distance. This python script calculates the distance between two geo-coordinates of format signed decimal degrees (lat,lon), eg. (40.6386, -73.9464).

### Prerequisites
* python 3

## How it works

The script converts both coordinates to unit vectors. It uses the lengths of
their difference and sum to compute the central angle with `atan2`. This keeps
short distances accurate and gives zero for identical coordinates.

Run the tests with `python -m unittest discover`.

## Authors
* **David Mårsäter** - *Initial work* 

See also the list of [contributors](https://github.com//DavidMarsater/distance-over-sphere/contributors) who participated in this project.

## License

This project is licensed under the MIT License - see the [LICENSE.md](LICENSE) file for details
