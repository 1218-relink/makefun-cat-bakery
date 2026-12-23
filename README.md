# A Cat Secretly Running a Christmas Bakery

[![make.fun bounty](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/1218-relink/makefun-cat-bakery/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/1218-relink/makefun-cat-bakery/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

Entry for the make.fun bounty [A Cat Secretly Running a Christmas Bakery](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf).

Run the entry offline with Python 3.8 or later.

```sh
python main.py
```

The script creates /output if needed and writes /output/entry.png, replacing any previous output. On Windows this path is rooted on the current drive. The process needs write access to that directory.

## Artwork and encoding

The supplied cat.jpg was converted locally with Pillow during preparation. The conversion used median-cut quantization, two rounds of k-means refinement and optimized PNG compression. It preserved the original dimensions without cropping. Palette conversion reduces the number of colors and is lossy.

main.py embeds the resulting PNG as Base64. It uses only the Python standard library and can run by itself without cat.jpg, Pillow or network access.

## Local verification

Both versions ran with `python -I -S main.py`. Checks covered PNG chunk checksums, decompression, dimensions and a file size limit of 1,048,576 bytes.

| Version | Palette | Pixels | Bytes |
| --- | ---: | ---: | ---: |
| First run | 192 | 1024 × 1024 | 658,067 |
| Final run | 256 | 1024 × 1024 | 717,853 |

The larger palette reduced the root mean square error in all three RGB channels compared with the decoded JPEG.

Final PNG SHA-256  
`9cad44e71a534bc7e231b4ee633db5ae63f983711801aefe121a45cef63572b9`

## License

The MIT license covers the Python code. The original and embedded artwork and the exported PNG are excluded from the code license. Their respective rights holders retain all rights.
