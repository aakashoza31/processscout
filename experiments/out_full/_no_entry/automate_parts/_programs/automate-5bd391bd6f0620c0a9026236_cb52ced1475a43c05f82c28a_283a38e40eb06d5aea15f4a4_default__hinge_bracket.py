import math

import sand3d as s3d


def hinge_bracket_alone():
    b0 = hinge_bracket_body()
    return s3d.assembly("hinge_bracket_alone", b0)


def hinge_bracket_body():
    return s3d.group(
        "hinge_bracket_body",
        s3d.transform(hinge_bracket("hinge_bracket"), x=0, y=0, z=14.56, rx=0, ry=0, rz=0),
    )


def hinge_bracket(
    name,
    w=17,
    crown_d=17,
    hook_d=25,
    pin_d=7,
    bevel=5,
    mount_d=11.25,
    mount_depth=15,
    cy=2.44,
    axis_z=5.75,
    bottom=-14.25,
    relief_r=15,
    relief_y=-21.06,
    relief_z=-8.53,
    lip_angle=150,
):
    r = crown_d / 2
    hr = hook_d / 2
    tangent = math.degrees(math.atan2(axis_z - relief_z, cy - relief_y))
    lip_y = hr * math.cos(math.radians(lip_angle))
    lip_z = axis_z + hr * math.sin(math.radians(lip_angle))
    intercept = lip_y + lip_z
    inner_angle = 45 + math.degrees(math.acos((intercept - axis_z) / (r * math.sqrt(2))))
    main = s3d.poly(
        [
            (-r, bottom - bevel),
            (r, bottom - bevel),
            (r, axis_z),
            s3d.arc(center=(0, axis_z), r=r, start=0, end=180),
        ]
    )
    outline = s3d.poly(
        [
            (-r, bottom - bevel),
            (r, bottom - bevel),
            (r, axis_z),
            s3d.arc(center=(0, axis_z), r=r, start=0, end=inner_angle),
            (lip_y, lip_z),
            s3d.arc(center=(0, axis_z), r=hr, start=lip_angle, end=180 + tangent),
            s3d.arc(center=(relief_y - cy, relief_z), r=relief_r, start=tangent, end=0),
            (-r, bottom - bevel),
        ]
    )
    body = s3d.extrude(name, main, w, both=True)
    s3d.chamfer(body, bevel, edges="top bottom")
    hook = s3d.extrude("hook", outline, w, both=True)
    envelope = s3d.revolve(
        "flanks",
        s3d.poly(
            [
                (0, -w / 2),
                (hr - bevel, -w / 2),
                (hr, -w / 2 + bevel),
                (hr, w / 2 - bevel),
                (hr - bevel, w / 2),
                (0, w / 2),
            ]
        ),
    )
    envelope = s3d.at(envelope, y=axis_z)
    s3d.intersect(hook, envelope)
    reach = hook_d * 2
    half = s3d.extrude(
        "notch_plane",
        s3d.poly(
            [
                (-reach, -reach),
                (reach, -reach),
                (reach, intercept - reach),
                (-reach, intercept + reach),
            ]
        ),
        w * 2,
        both=True,
    )
    s3d.intersect(hook, half)
    s3d.join(body, hook)
    silhouette = s3d.extrude("outline_limit", outline, w * 2, both=True)
    s3d.intersect(body, silhouette)
    body = s3d.at(body, rx=90, rz=90, y=cy)
    trim = s3d.at(s3d.box("trim", w * 2, hook_d * 2, bevel * 2), z=bottom - bevel * 2)
    s3d.cut(body, trim)
    s3d.hole(body, pin_d, on=s3d.Frame((w / 2, cy, axis_z), normal=(1, 0, 0)))
    mounting_bore(body, mount_d, mount_depth, cy, bottom, bevel / 2)
    return body


def mounting_bore(body, diameter, depth, cy, bottom, radius):
    s3d.hole(body, diameter, depth=depth, on=s3d.Frame((0, cy, bottom), normal=(0, 0, -1)))
    s3d.fillet(body, radius, edges="hole.bottom")
