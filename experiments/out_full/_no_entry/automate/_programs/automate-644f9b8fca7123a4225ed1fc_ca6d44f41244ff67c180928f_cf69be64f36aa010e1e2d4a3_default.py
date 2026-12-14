import sand3d as s3d


def telescoping_linkage():
    part_d = part_d_body()
    fixed_handle = crank_arm(part_d, "fixed_handle", x=-118.87, y=3.28, z=23.29)
    sliding_carriage = telescoping_link(part_d, "sliding_carriage", x=26.13, y=2.87, z=23.9, ry=-90)
    moving_handle = crank_arm(sliding_carriage, "moving_handle", x=-0.61, y=-0.42, z=-92.55, rx=90, ry=-70.9, rz=90)
    return s3d.assembly("telescoping_linkage", part_d, fixed_handle, sliding_carriage, moving_handle)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def telescoping_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 160))
    return body


def part_d_body():
    pivot_hub_1 = s3d.transform(pivot_hub("pivot_hub_1"), x=-108.86, y=3.28, z=23.29, rx=180)
    outer_sleeve_piece = s3d.transform(outer_sleeve("outer_sleeve"), x=-28.87, y=2.87, z=23.9)
    return s3d.group("part_d_body", pivot_hub_1, outer_sleeve_piece)


def handle_body(name):
    piece = s3d.transform(crank_handle(f"{name}_piece"), x=0.11, y=6.09, z=-9.79)
    return s3d.group(name, piece)


def sliding_carriage_body(name):
    pivot = s3d.transform(pivot_hub(f"{name}_pivot_hub"), x=-0.61, y=-0.42, z=-82.54, ry=-90)
    rod = s3d.transform(inner_rod(f"{name}_inner_rod"), z=-40, ry=90)
    return s3d.group(name, pivot, rod)


def crank_handle(
    name,
    width=40.29,
    depth=19.55,
    height=27,
    strap_t=3,
    end_d=10,
    bore_d=4,
    nose_d=7.37,
    stem_d=3.89,
    stem_h=8,
    ball_d=9.52,
):
    import math

    pitch = width - end_d
    mount_z = -height / 2 + end_d / 2
    rear_y = depth / 2
    front_y = rear_y - strap_t
    pivot_x = -0.11
    pivot_y = -6.09
    web_z = mount_z + end_d / 2 - strap_t
    strap = s3d.extrude(name, s3d.slot(width, end_d), strap_t, both=True)
    strap = s3d.at(strap, rx=90, y=rear_y - strap_t / 2, z=mount_z)
    drill_mounts(strap, bore_d, pitch, rear_y, mount_z)
    radius = nose_d / 2
    angle = 18
    dx = radius * math.cos(math.radians(angle))
    nose_y = pivot_y - radius * math.sin(math.radians(angle))
    root_x = dx + (front_y - nose_y) * math.tan(math.radians(angle))
    profile = s3d.poly(
        [
            (pivot_x - root_x, front_y),
            (pivot_x - dx, nose_y),
            s3d.arc(center=(pivot_x, pivot_y), r=radius, start=180 + angle, end=360 - angle),
            (pivot_x + root_x, front_y),
        ]
    )
    web = s3d.at(s3d.extrude("web", profile, strap_t), z=web_z)
    shaft = s3d.at(s3d.cylinder("stem", stem_d, stem_h), x=pivot_x, y=pivot_y, z=web_z + strap_t)
    ball = s3d.at(s3d.sphere("ball", ball_d), x=pivot_x, y=pivot_y, z=height / 2 - ball_d)
    return s3d.join(strap, web, shaft, ball)


def drill_mounts(ob, d, pitch, y, z):
    return s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, z), normal=(0, 1, 0))))


def pivot_hub(name, w=49.97, d=29.95, h=20, bore_d=9.88, side_d=15, side_len=22.29):
    hub = s3d.at(s3d.extrude(name, s3d.circle(d), h, both=True), x=-10.01)
    tube = s3d.at(s3d.extrude("side_tube", s3d.circle(side_d), side_len, both=True), x=13.84, y=0.42, z=-0.61, ry=90)
    s3d.join(hub, tube)
    s3d.hole(hub, bore_d, depth=15, on=s3d.Frame((-10.01, 0, 10)))
    s3d.hole(hub, 10, depth=21.04, on=s3d.Frame((24.985, 0.42, -0.61), normal=(1, 0, 0)))
    return hub


def inner_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 80.0, both=True), ry=90)


def outer_sleeve(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 110.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, ry=90)
