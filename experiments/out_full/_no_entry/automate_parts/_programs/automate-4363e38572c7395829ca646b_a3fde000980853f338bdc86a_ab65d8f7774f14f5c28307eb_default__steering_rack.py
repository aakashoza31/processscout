import math

import sand3d as s3d


def steering_rack_alone():
    b0 = steering_rack_body()
    return s3d.assembly("steering_rack_alone", b0)


def steering_rack_body():
    return s3d.group(
        "steering_rack_body",
        s3d.transform(steering_rack("steering_rack"), x=0, y=0, z=13.2, rx=0, ry=0, rz=0),
    )


def steering_rack(
    name,
    length=145.02,
    depth=51.95,
    height=26.4,
    eye_width=25,
    eye_wall=5,
    rack_span=80,
    rack_depth=10,
    eye_height=17,
    root_height=10,
    tooth_pitch=5,
    eye_offset=1,
):
    eye_x = (length - eye_width) / 2
    rack_y = depth / 2 - rack_depth / 2
    eye_top = -height / 2 + eye_height
    root_bottom = eye_top - tooth_pitch
    root_top = root_bottom + root_height
    bar = s3d.at(
        s3d.extrude(name, s3d.rect(rack_span, rack_depth), root_height), y=rack_y, z=root_bottom
    )
    bar = add_teeth(
        bar, rack_span, rack_depth, tooth_pitch, rack_y, root_top, height / 2 - root_top
    )
    eye = s3d.at(
        s3d.extrude("eye", s3d.ellipse(eye_width, depth - 2 * eye_offset), eye_height),
        x=eye_x,
        y=-eye_offset,
        z=-height / 2,
    )
    web = s3d.at(
        s3d.extrude(
            "web",
            s3d.poly(
                [
                    (rack_span / 2, depth / 2),
                    (eye_x, depth / 2 - 2 * eye_offset),
                    (eye_x - eye_width / 2, 0),
                    (rack_span / 2, rack_y - rack_depth / 2),
                ]
            ),
            eye_height,
        ),
        z=-height / 2,
    )
    eye = s3d.join(eye, web)
    eye = s3d.pocket(
        eye,
        s3d.ellipse(eye_width - 2 * eye_wall, depth - 2 * (eye_wall + eye_offset)),
        on=s3d.Frame((eye_x, -eye_offset, eye_top)),
    )
    other = s3d.transform(s3d.copy(eye), mirror="x")
    return s3d.join(bar, eye, other)


def add_teeth(ob, span, depth, pitch, y, z, h):
    tooth = s3d.extrude(
        "tooth",
        s3d.poly([(-pitch / 2, 0), (-pitch / 8, h), (pitch / 8, h), (pitch / 2, 0)]),
        depth,
        both=True,
    )
    tooth = s3d.at(tooth, rx=90)
    teeth = s3d.at(tooth, on=s3d.grid(int(span / pitch), 1, pitch), y=y, z=z)
    return s3d.join(ob, teeth)
