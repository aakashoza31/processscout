import math

import sand3d as s3d


def lettered_nameplate_alone():
    b0 = lettered_nameplate_body()
    return s3d.assembly("lettered_nameplate_alone", b0)


def lettered_nameplate_body():
    return s3d.group(
        "lettered_nameplate_body",
        s3d.transform(
            lettered_nameplate("lettered_nameplate"), x=0, y=0, z=115.53, rx=0, ry=0, rz=0
        ),
    )


def lettered_nameplate(name, width=637.6, depth=12.7, height=229.9, title_size=80, caption_size=48):
    w, h = width / 2, height / 2
    outline = s3d.poly(
        [
            (-w + depth / 2, h),
            (w - depth / 2, h),
            s3d.spline(
                [
                    (w - depth / 2, h),
                    (w, h / 4),
                    (w - depth / 2, -h / 2),
                    (w, -h + depth / 2),
                    (w - depth / 2, -h),
                ]
            ),
            s3d.spline(
                [
                    (w - depth / 2, -h),
                    (w * 0.67, -h + depth / 2),
                    (w * 0.35, -h),
                    (w * 0.08, -h + depth / 2),
                    (-w * 0.06, -h),
                    (-w * 0.18, -h + depth / 2),
                    (-w * 0.44, -h),
                    (-w * 0.72, -h + depth / 2),
                    (-w + depth / 2, -h),
                ]
            ),
            s3d.spline(
                [
                    (-w + depth / 2, -h),
                    (-w, -h + depth / 2),
                    (-w + depth / 2, -h / 2),
                    (-w, h / 4),
                    (-w + depth / 2, h),
                ]
            ),
        ]
    )
    plate = s3d.extrude(name, outline, depth, both=True)
    plate = inscription(
        plate,
        "Gymnastics",
        title_size,
        -width / 30,
        height / 6,
        depth,
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    plate = inscription(
        plate,
        "Your Name Here",
        caption_size,
        -width / 30,
        -height / 5,
        depth,
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    )
    return s3d.at(plate, rx=90)


def inscription(plate, wording, size, x, y, depth, font):
    letters = s3d.extrude("lettering", s3d.text(wording, size, font=font), depth * 2, both=True)
    return s3d.cut(plate, s3d.at(letters, x=x, y=y))
