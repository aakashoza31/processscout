import sand3d as s3d


def rolling_storage_cart():
    part_d = part_d_body()
    front_left_wheel = wheel(part_d, "front_left_wheel", x=-276.25, y=-260.35, z=25.44, ry=90)
    rear_left_wheel = wheel(part_d, "rear_left_wheel", x=-276.25, y=260.35, z=25.44, ry=90)
    front_right_wheel = wheel(part_d, "front_right_wheel", x=301.6, y=260.35, z=25.44, ry=90)
    rear_right_wheel = wheel(part_d, "rear_right_wheel", x=301.6, y=-260.35, z=25.44, ry=90)
    return s3d.assembly(
        "rolling_storage_cart", part_d, front_left_wheel, rear_left_wheel, front_right_wheel, rear_right_wheel
    )


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body_obj = s3d.at(wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", wheel_body_obj, frame, kind="continuous")
    return wheel_body_obj


def part_d_body():
    caster_fork_1 = s3d.transform(caster_fork("caster_fork_1"), x=-288.95, y=260.35, z=34.96, rz=90)
    shelf_panel_1 = s3d.transform(block("shelf_panel_1", 558.8, 609.6, 19.05), x=-0.02, y=0, z=73.06, rz=90)
    side_panel_1 = s3d.transform(block("side_panel_1", 609.6, 19.05, 752.48), x=-0.02, y=269.88, z=458.83)
    back_panel = s3d.transform(block("back_panel", 520.7, 19.05, 752.48), x=-295.3, y=0, z=458.83, rz=90)
    caster_fork_2 = s3d.transform(caster_fork("caster_fork_2"), x=288.9, y=-260.35, z=34.96, rz=90)
    caster_fork_3 = s3d.transform(caster_fork("caster_fork_3"), x=-288.95, y=-260.35, z=34.96, rz=90)
    shelf_panel_2 = s3d.transform(block("shelf_panel_2", 558.8, 609.6, 19.05), x=-0.02, y=0, z=844.59, rz=90)
    caster_fork_4 = s3d.transform(caster_fork("caster_fork_4"), x=288.9, y=260.35, z=34.96, rz=90)
    side_panel_2 = s3d.transform(block("side_panel_2", 609.6, 19.05, 752.48), x=-0.02, y=-269.87, z=458.83)
    return s3d.group(
        "part_d_body",
        caster_fork_1,
        shelf_panel_1,
        side_panel_1,
        back_panel,
        caster_fork_2,
        caster_fork_3,
        shelf_panel_2,
        caster_fork_4,
        side_panel_2,
    )


def wheel_body(name):
    wheel_piece = s3d.transform(caster_wheel(f"{name}_piece"), z=-12.7, rx=90)
    return s3d.group(name, wheel_piece)


def caster_fork(name, width=38.1, depth=31.75, height=57.15, bore_d=6.35, ear_pitch=28.57, ear_t=3.175):
    radius = width / 2
    axle_z = -height / 2 + radius
    top_z = height / 2
    crown_t = height / 2 - 25.4
    crown = s3d.at(s3d.extrude("crown", s3d.rect(width, depth), crown_t, both=True), z=top_z - crown_t / 2)
    upper_h = 25.4 - axle_z
    ear = s3d.extrude("ear", s3d.rect(width, ear_t), upper_h, both=True)
    ear = s3d.at(ear, z=axle_z + upper_h / 2, y=-(depth - ear_t) / 2)
    lower = s3d.extrude("lower", s3d.circle(width), ear_t, both=True)
    lower = s3d.at(lower, rx=90, z=axle_z, y=-(depth - ear_t) / 2)
    ear = s3d.join(ear, lower)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    part = s3d.join(crown, ear, other)
    s3d.hole(part, bore_d, depth=ear_t, on=s3d.grid(1, 2, 0, ear_pitch).move(z=axle_z))
    return part


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def caster_wheel(name):
    ob = s3d.extrude(name, s3d.circle(50.8), 25.4, both=True)
    s3d.hole(ob, 50.75)
    return s3d.at(ob, rx=90)
