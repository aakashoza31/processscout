import math

import sand3d as s3d


def chuck_jaw_alone():
    b0 = chuck_jaw_body()
    return s3d.assembly("chuck_jaw_alone", b0)


def chuck_jaw_body():
    return s3d.group(
        "chuck_jaw_body",
        s3d.transform(chuck_jaw("chuck_jaw"), x=0, y=0, z=5.6, rx=0, ry=0, rz=0),
    )


def chuck_jaw(
    name,
    width=8.46,
    depth=11.4,
    height=11.2,
    bore_d=5.75,
    bore_depth=5,
    groove_d=6,
    groove_y=7.2,
    taper=5,
    nose_angle=30,
    rim=0.5,
):
    front = groove_y - width / 2 * math.tan(math.radians(nose_angle))
    outline = s3d.poly(
        [
            (-width / 2, -depth / 2),
            (width / 2, -depth / 2),
            (width / 2, front),
            (0, groove_y),
            (-width / 2, front),
        ]
    )
    body = s3d.extrude(name, outline, height, both=True)
    body = side_taper(body, width, depth, height, taper)
    s3d.hole(body, groove_d, on=s3d.Frame((0, groove_y, height / 2)))
    s3d.fillet(body, rim, edges="hole")
    s3d.hole(body, bore_d, on=s3d.bbox(body, "-Y").move(z=height / 2), depth=bore_depth)
    return body


def side_taper(body, width, depth, height, angle):
    top_width = width - 2 * height * math.tan(math.radians(angle))
    profile = s3d.poly(
        [
            (-width / 2, -height / 2),
            (width / 2, -height / 2),
            (top_width / 2, height / 2),
            (-top_width / 2, height / 2),
        ]
    )
    tool = s3d.extrude("taper envelope", profile, depth * 2, both=True)
    tool = s3d.at(tool, rx=90)
    return s3d.intersect(body, tool)
