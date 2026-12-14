import math

import sand3d as s3d


def center_tray_alone():
    b0 = center_tray_body()
    return s3d.assembly("center_tray_alone", b0)


def center_tray_body():
    return s3d.group(
        "center_tray_body",
        s3d.transform(center_tray("center_tray"), x=0, y=0, z=17.5, rx=0, ry=0, rz=0),
    )


def center_tray(
    name, w=140, d=110, h=35, wall=1.5, band=2.5, floor=2, corner=15, pad_height=16, tip=15.59
):
    main = s3d.extrude(name, s3d.rect(w - 2 * band, d - 2 * band, r=corner - band), h, both=True)
    belt = s3d.extrude("belt", s3d.rect(w, d, r=corner), h - 20, both=True)
    main = s3d.join(main, belt)
    cavity = s3d.at(
        s3d.extrude(
            "inside", s3d.rect(w - 2 * (band + wall), d - 2 * (band + wall), r=corner), h - floor
        ),
        z=-h / 2 + floor,
    )
    main = s3d.cut(main, cavity)
    pad = support_pad("pad", d / 2 - band - wall, corner, tip, pad_height, h, floor)
    opposite = s3d.transform(s3d.copy(pad), mirror="y")
    return s3d.join(main, pad, opposite)


def support_pad(name, back, radius, tip, height, h, floor):
    span = radius * 1.5
    neck = radius / 2
    outline = s3d.poly(
        [
            (-span, back),
            s3d.arc(center=(-span, back - radius), r=radius, start=90, end=0),
            s3d.spline([(-span + radius, back - radius), (-neck, tip + height / 2), (-neck, tip)]),
            (neck, tip),
            s3d.spline([(neck, tip), (neck, tip + height / 2), (span - radius, back - radius)]),
            s3d.arc(center=(span, back - radius), r=radius, start=180, end=90),
            (-span, back),
        ]
    )
    pad = s3d.at(s3d.extrude(name, outline, height), z=-h / 2 + floor)
    return s3d.fillet(pad, height / 4, edges="top")
