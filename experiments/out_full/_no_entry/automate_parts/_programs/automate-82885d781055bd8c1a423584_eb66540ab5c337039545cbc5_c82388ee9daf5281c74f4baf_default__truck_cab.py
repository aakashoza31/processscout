import math

import sand3d as s3d


def truck_cab_alone():
    b0 = truck_cab_body()
    return s3d.assembly("truck_cab_alone", b0)


def truck_cab_body():
    return s3d.group(
        "truck_cab_body",
        s3d.transform(truck_cab("truck_cab"), x=0, y=0, z=31.97, rx=0, ry=0, rz=0),
    )


def truck_cab(
    name,
    w=65,
    d=63,
    h=63.94,
    roof=8.03,
    radius=5,
    step_z=-11.69,
    post_d=7.5,
    post_h=15,
    cap_d=9.5,
    cap_h=8.91,
    inset=2.5,
):
    low = -h / 2
    left = -w / 2
    shoulder = left + radius
    neck = left + 17.5
    outline = s3d.poly(
        [
            (left, low + radius),
            s3d.arc(center=(shoulder, low + radius), r=radius, start=180, end=270),
            (w / 2, low),
            (w / 2, roof),
            (neck + radius, roof),
            s3d.arc(center=(neck + radius, roof - radius), r=radius, start=90, end=180),
            (neck, step_z + radius),
            s3d.arc(center=(neck - radius, step_z + radius), r=radius, start=0, end=-90),
            (shoulder, step_z),
            s3d.arc(center=(shoulder, step_z - radius), r=radius, start=90, end=180),
        ]
    )
    cab = s3d.at(s3d.extrude(name, outline, d - 3, both=True), rx=90)
    cab = roof_mount(cab, w / 2 - 2 * radius, 4 * radius, roof, post_d, post_h, cap_d, cap_h, h)
    return glazing(cab, neck, d - 3, roof, radius, inset)


def roof_mount(cab, x, y, z, diameter, length, cap_d, cap_h, h):
    stem = s3d.at(s3d.cylinder("stem", diameter, length), x=x, y=y, z=z)
    cap = s3d.at(s3d.cylinder("cap", cap_d, cap_h), x=x, y=y, z=z + length)
    slope = 0.46 / 0.89
    top = h / 2 - cap_d / 2 * slope
    cutter = s3d.at(
        s3d.extrude(
            "slope",
            s3d.poly(
                [
                    (x - cap_d, top - cap_d * slope),
                    (x + cap_d, top + cap_d * slope),
                    (x + cap_d, h),
                    (x - cap_d, h),
                ]
            ),
            cap_d * 2,
            both=True,
        ),
        rx=90,
        y=y,
    )
    s3d.cut(cap, cutter)
    s3d.join(cab, stem, cap)
    s3d.hole(cab, 5, on=s3d.Frame((x, y, h / 2)), depth=22.74)
    return cab


def glazing(cab, neck, depth, roof, r, inset):
    s3d.pocket(
        cab,
        s3d.rect(4 * r, 2 * r),
        depth=inset,
        on=s3d.Frame((neck, 0, roof - 2 * r), normal=(-1, 0, 0)),
    )
    s3d.pocket(
        cab,
        s3d.rect(4 * r, 3 * r),
        depth=inset,
        on=s3d.Frame((0, depth / 2, roof - 2 * r), normal=(0, 1, 0)),
    )
    s3d.pocket(
        cab,
        s3d.rect(4 * r, 3 * r),
        depth=inset,
        on=s3d.Frame((0, -depth / 2, roof - 2 * r), normal=(0, -1, 0)),
    )
    handle = s3d.at(s3d.box("handle", inset / 2, 3, r), x=2 * r, y=depth / 2, z=roof - 6 * r)
    twin = s3d.transform(s3d.copy(handle), mirror="y")
    return s3d.join(cab, handle, twin)
