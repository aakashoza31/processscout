import math

import sand3d as s3d


def part_h_alone():
    b0 = part_h_body()
    return s3d.assembly("part_h_alone", b0)


def part_h_body():
    return s3d.group(
        "part_h_body",
        s3d.transform(part_h("part_h"), x=0, y=0, z=225, rx=0, ry=0, rz=0),
    )


def part_h(
    name,
    w=144,
    d=606,
    h=450,
    wall=5,
    channel_h=50,
    shoulder=192,
    corner=38,
    bore_d=8,
    bore_pitch=92,
    bore_y=229,
    nose_y=277,
):
    arm_w = w - 4 * wall
    arm_l = d / 2 + shoulder
    roof = s3d.at(
        s3d.extrude(name, s3d.rect(arm_w, arm_l), wall), y=(shoulder - d / 2) / 2, z=h / 2 - wall
    )
    side = s3d.at(
        s3d.extrude("arm_side", s3d.rect(wall, arm_l), channel_h),
        x=(arm_w - wall) / 2,
        y=(shoulder - d / 2) / 2,
        z=h / 2 - channel_h,
    )
    twin = s3d.transform(s3d.copy(side), mirror="x")
    end = s3d.at(
        s3d.extrude("end", s3d.rect(arm_w, wall), channel_h),
        y=-d / 2 + wall / 2,
        z=h / 2 - channel_h,
    )
    cap = upright_cap("cap", w, d / 2, shoulder, corner, channel_h, h / 2 - channel_h)
    leg = upright_walls("upright", w, d / 2, shoulder, corner, wall, h)
    body = s3d.join(roof, side, twin, end, cap, leg)
    drill_cap(body, bore_d, bore_pitch, bore_y, nose_y, h / 2, channel_h)
    return body


def upright_cap(name, w, back, front, corner, depth, z):
    outline = s3d.poly(
        [
            (-w / 2, front),
            (w / 2, front),
            (w / 2, back - corner),
            (w / 2 - corner, back),
            (-w / 2 + corner, back),
            (-w / 2, back - corner),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, depth), z=z)


def upright_walls(name, w, back, front, corner, t, h):
    inner_corner = corner - 2 * t + t * 2**0.5
    outline = s3d.poly(
        [
            (-w / 2, front),
            (-w / 2, back - corner),
            (-w / 2 + corner, back),
            (w / 2 - corner, back),
            (w / 2, back - corner),
            (w / 2, front),
            (w / 2 - t, front),
            (w / 2 - t, back - t - inner_corner),
            (w / 2 - t - inner_corner, back - t),
            (-w / 2 + t + inner_corner, back - t),
            (-w / 2 + t, back - t - inner_corner),
            (-w / 2 + t, front),
        ]
    )
    return s3d.extrude(name, outline, h, both=True)


def drill_cap(body, d, pitch, y, nose, top, depth):
    s3d.hole(body, d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, top))), depth=depth)
    s3d.hole(body, d, on=s3d.Frame((0, nose, top)), depth=depth)
