import math

import sand3d as s3d


def curved_lever_alone():
    b0 = curved_lever_body()
    return s3d.assembly("curved_lever_alone", b0)


def curved_lever_body():
    return s3d.group(
        "curved_lever_body",
        s3d.transform(curved_lever("curved_lever"), x=0, y=0, z=38.62, rx=0, ry=0, rz=0),
    )


def curved_lever(
    name,
    width=45.24,
    thickness=6.35,
    height=77.24,
    stem_x=-4.38,
    shoulder_x=-14.99,
    ledge_z=26.38,
    recess_z=34.38,
    right_top_z=38.38,
    outer_radius=47.72,
    inner_radius=31.185,
    outer_x=32.73,
    bend_z=-8.62,
    inner_x=22.96,
    inner_z=-23.62,
    bore_d=3,
):
    top = height / 2
    bottom = -top
    outer_end = math.degrees(math.atan2(bottom - bend_z, stem_x - outer_x)) + 360
    inner_start = math.degrees(math.atan2(bottom - inner_z, stem_x - inner_x)) + 360
    inner_end = math.degrees(math.atan2(bend_z - inner_z, stem_x - inner_x))
    outline = s3d.poly(
        [
            (-width / 2, ledge_z),
            (shoulder_x, ledge_z - (shoulder_x + width / 2) * 0.625),
            (shoulder_x, bend_z),
            s3d.arc(center=(outer_x, bend_z), r=outer_radius, start=180, end=outer_end),
            (stem_x, bottom),
            s3d.arc(center=(inner_x, inner_z), r=inner_radius, start=inner_start, end=inner_end),
            (stem_x, ledge_z),
            (width / 2, ledge_z),
            (width / 2, right_top_z),
            (15.62, right_top_z),
            (15.62, recess_z),
            (-10.75, recess_z),
            (shoulder_x, top),
            (-width / 2, top),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return pivot_bore(part, (-16.12, 0, 30.12), bore_d)


def pivot_bore(part, position, diameter):
    return s3d.hole(part, diameter, on=s3d.Frame(origin=position, normal=(0, 1, 0)))
