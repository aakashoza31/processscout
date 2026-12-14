import math

import sand3d as s3d


def wall_hook_rail_alone():
    b0 = wall_hook_rail_body()
    return s3d.assembly("wall_hook_rail_alone", b0)


def wall_hook_rail_body():
    return s3d.group(
        "wall_hook_rail_body",
        s3d.transform(wall_hook_rail("wall_hook_rail"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def wall_hook_rail(
    name, w=469.9, d=210.72, h=101.6, t=15.875, pitch=152.4, rail_t=12.7, radius=53.975
):
    back = -d / 2
    rail = s3d.at(s3d.extrude(name, s3d.rect(w, rail_t), h, both=True), y=back + rail_t / 2)
    hooks = hook_outline(t, d, radius, pitch)
    hooks = s3d.at(hooks, on=s3d.grid(3, 1, pitch))
    rail = s3d.join(rail, hooks)
    ribs = support_rib(t, h, rail_t, d)
    ribs = s3d.at(ribs, on=s3d.grid(3, 1, pitch))
    return s3d.join(rail, ribs)


def hook_outline(t, d, radius, pitch):
    cx = -19.0
    cy = 34.4
    half_open = 25.4
    dy = math.sqrt(radius * radius - half_open * half_open)
    a = math.degrees(math.acos(half_open / radius))
    left = cx - half_open
    right = cx + half_open
    back = -d / 2 + 12.7
    front = d / 2 - 1.05
    profile = s3d.poly(
        [
            (left - 25.4, back),
            (pitch / 2 - 25.4, back),
            (25.4, front),
            (left, front),
            (left, cy + dy),
            s3d.arc(center=(cx, cy), r=radius, start=180 - a, end=a),
            (right, cy - dy),
            s3d.arc(center=(cx, cy), r=radius, start=-a, end=-180 + a),
            (left - 25.4, back),
        ]
    )
    return s3d.extrude("hook", profile, t, both=True)


def support_rib(t, h, rail_t, d):
    profile = s3d.poly(
        [(-d / 2 + rail_t, -h / 2), (-d / 2 + rail_t + h / 2, -t / 2), (-d / 2 + rail_t, -t / 2)]
    )
    rib = s3d.extrude("rib", profile, t, both=True)
    return s3d.at(rib, rx=90, rz=90)
