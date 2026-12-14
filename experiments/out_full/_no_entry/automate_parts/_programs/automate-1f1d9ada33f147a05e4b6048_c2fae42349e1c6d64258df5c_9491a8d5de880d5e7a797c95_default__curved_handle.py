import math

import sand3d as s3d


def curved_handle_alone():
    b0 = curved_handle_body()
    return s3d.assembly("curved_handle_alone", b0)


def curved_handle_body():
    return s3d.group(
        "curved_handle_body",
        s3d.transform(curved_handle("curved_handle"), x=0, y=0, z=2.38, rx=0, ry=0, rz=0),
    )


def curved_handle(name, length=138.33, width=25.4, thickness=4.76, bore_d=6.35):
    neck = length / 2 - thickness
    band_width = width / 2
    rise = width / 2
    outline = handle_outline(neck, rise, band_width)
    band = s3d.extrude(name, outline, thickness, both=True)
    tab = s3d.at(
        s3d.extrude("tab", s3d.rect(thickness, bore_d), thickness, both=True),
        x=length / 2 - thickness / 2,
        y=-bore_d,
    )
    band = s3d.join(band, tab, s3d.transform(s3d.copy(tab), mirror="x"))
    return s3d.hole(band, bore_d, on=(0, bore_d))


def handle_outline(neck, rise, band_width):
    upper = s3d.spline(
        [(-neck, 0), (-neck / 2, rise * 0.7), (0, rise), (neck / 2, rise * 0.7), (neck, 0)]
    )
    lower = s3d.spline(
        [
            (neck, -band_width),
            (neck / 2, rise * 0.7 - band_width),
            (0, rise - band_width),
            (-neck / 2, rise * 0.7 - band_width),
            (-neck, -band_width),
        ]
    )
    return s3d.poly([(-neck, 0), upper, (neck, -band_width), lower])
