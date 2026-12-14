import math
import sand3d as s3d


def pivoting_linkage():
    handle_assembly = handle_assembly_body()
    link_arm = arm(handle_assembly, "link_arm", x=-38.4, y=17.95, z=10.3, rx=90, ry=18.82)
    sleeve = guide_sleeve(handle_assembly, "sleeve", x=-37.04, y=11.43, z=16.14, rx=-12.64, ry=3.33, rz=-75.48)
    sliding_rod = push_rod(sleeve, "sliding_rod", z=118.5, rz=100.85)
    rod_end = rod_clevis(sliding_rod, "rod_end", z=67.5, rx=180, rz=176.04)
    mount_plate = plate(rod_end, "mount_plate", x=-7, z=-13.5, rx=-90, ry=45.43, rz=-90)
    return s3d.assembly("pivoting_linkage", handle_assembly, link_arm, sleeve, sliding_rod, rod_end, mount_plate)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_arm = s3d.at(link_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", link_arm, frame, kind="continuous")
    return link_arm


def guide_sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sleeve = s3d.at(sleeve_body(name), on=frame)
    s3d.joint(f"{name}_spin", sleeve, frame, kind="continuous")
    return sleeve


def push_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-43.5, 0))
    s3d.joint(f"{name}_spin", sliding_rod, frame, kind="continuous")
    return sliding_rod


def rod_clevis(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_end = s3d.at(rod_end_body(name), on=frame)
    s3d.joint(f"{name}_spin", rod_end, frame, kind="continuous")
    return rod_end


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mount_plate = s3d.at(mount_plate_body(name), on=frame)
    s3d.joint(f"{name}_spin", mount_plate, frame, kind="continuous")
    return mount_plate


def handle_assembly_body():
    pivot_bearing_piece = s3d.transform(pivot_bearing("pivot_bearing_piece"), x=-38.31, y=11.2, z=8.55, ry=-3.05)
    handle_grip_piece = s3d.transform(handle_grip("handle_grip_piece"), x=-36.7, y=10.81, z=17.61, rx=103.06, rz=90)
    return s3d.group("handle_assembly", pivot_bearing_piece, handle_grip_piece)


def link_arm_body(name):
    piece = s3d.transform(connecting_link(f"{name}_piece"), x=0.75, y=100, z=5.5)
    return s3d.group(name, piece)


def sleeve_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=12, length=150, bore=10), z=75)
    return s3d.group(name, piece)


def sliding_rod_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=10, length=150, bore=6.6))
    return s3d.group(name, piece)


def rod_end_body(name):
    piece = s3d.transform(rod_end_block(f"{name}_piece"), x=-0.75, z=-5.5, rx=-90)
    return s3d.group(name, piece)


def mount_plate_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), x=25, y=2.63, z=-1.5, rx=-90)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def rod_end_block(
    name,
    width=12.5,
    length=26,
    thickness=10,
    bore_d=4.5,
    shaft_d=6.8,
    head_d=10,
    shaft_length=15,
    shaft_x=0.75,
):
    eye_y = length / 2 - head_d / 2
    shoulder_y = -length / 2 + shaft_length
    outline = s3d.poly(
        [
            (-thickness / 2, shoulder_y - eye_y),
            (thickness / 2, shoulder_y - eye_y),
            (head_d / 2, 0),
            s3d.arc(center=(0, 0), r=head_d / 2, start=0, end=180),
        ]
    )
    head = s3d.extrude(name, outline, width, both=True)
    cross_bore(head, bore_d)
    head = s3d.at(head, y=eye_y, ry=90)
    stem = s3d.at(
        s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True),
        x=shaft_x,
        y=-length / 2 + shaft_length / 2,
        rx=90,
    )
    return s3d.join(head, stem)


def cross_bore(part, diameter):
    s3d.hole(part, diameter)


def connecting_link(name, width=12.5, length=212, height=12.5, thickness=1.5, hole_d=4.5):
    lower = s3d.extrude("lower", s3d.slot(length, width), thickness, both=True)
    lower = s3d.at(lower, z=-height / 2 + thickness / 2, rz=90)
    upright = s3d.extrude("upright", s3d.rect(thickness, length - 36), height, both=True)
    upright = s3d.at(upright, x=width / 2 - thickness / 2)
    s3d.join(lower, upright)
    frames = s3d.grid(1, 2, 0, length - 12).move(x=-0.75, z=-height / 2 + thickness)
    s3d.hole(lower, hole_d, on=frames)
    return lower


def pivot_bearing(
    name,
    width=12,
    depth=12,
    height=16,
    foot_thickness=3,
    bore_d=4.5,
    edge_radius=2,
    bore_height=1.75,
):
    top = bore_height + width / 2
    bottom = top - height
    outline = s3d.poly(
        [
            (-width / 2, bottom - edge_radius),
            (width / 2, bottom - edge_radius),
            (width / 2, bore_height),
            s3d.arc(center=(0, bore_height), r=width / 2, start=0, end=180),
        ]
    )
    upright = s3d.extrude(name, outline, depth / 2)
    upright = round_front(upright, edge_radius)
    upright = s3d.at(upright, rx=90, y=depth / 2)
    limit = s3d.at(s3d.extrude("trim", s3d.rect(width, depth), height, both=True), z=(bottom + top) / 2)
    upright = s3d.intersect(upright, limit)
    foot = s3d.at(s3d.extrude("foot", s3d.rect(width, depth, r=edge_radius), foot_thickness), z=bottom)
    part = s3d.join(upright, foot)
    return bearing_bore(part, bore_d, depth / 2, bore_height)


def round_front(ob, radius):
    return s3d.fillet(ob, radius, edges="bottom")


def bearing_bore(ob, diameter, front, height):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, front, height), normal=(0, 1, 0)))


def handle_grip(
    name,
    width=11.23,
    length=27,
    height=12,
    bore_d=4.5,
    handle_d=10,
    handle_length=15,
    boss_d=9.5,
    boss_length=2.33,
):
    head_x = height / 2 - width / 2
    head_y = -length / 2 + height / 2
    neck_length = length - height - handle_length + height / 2
    head = rounded_lug(name, height, neck_length, head_x, head_y)
    boss = s3d.extrude("boss", s3d.circle(boss_d), boss_length, both=True)
    boss = s3d.at(boss, x=-width / 2 + boss_length / 2, y=head_y, ry=90)
    grip = s3d.extrude("grip", s3d.circle(handle_d), handle_length, both=True)
    grip = s3d.at(grip, x=width / 2 - handle_d / 2, y=(length - handle_length) / 2, rx=90)
    head = s3d.join(head, boss, grip)
    return handle_grip_cross_bore(head, bore_d, head_y, width)


def rounded_lug(name, diameter, neck_length, x, y):
    ball = s3d.at(s3d.sphere(name, diameter), x=x, y=y, z=-diameter / 2)
    neck = s3d.extrude("neck", s3d.circle(diameter), neck_length, both=True)
    neck = s3d.at(neck, x=x, y=y + neck_length / 2, rx=90)
    head = s3d.join(ball, neck)
    return s3d.split(head, s3d.Frame((x, 0, 0), normal=(-1, 0, 0)))


def handle_grip_cross_bore(ob, diameter, y, width):
    return s3d.hole(ob, diameter, on=s3d.Frame((-width / 2, y, 0), normal=(-1, 0, 0)))


def mounting_plate(
    name,
    w=70.5,
    t=3,
    h=75.75,
    lobe_d=20.5,
    crown_d=41,
    bore_d=25,
    screw_d=4.5,
    foot_pitch=30,
    rise=25,
    crown_rise=20,
):
    r = lobe_d / 2
    side_pitch = w - lobe_d
    top_z = h / 2 - crown_d / 2
    side_z = top_z - crown_rise
    foot_z = side_z - rise
    upper = math.degrees(
        math.acos((crown_d / 2 - r) / math.hypot(side_pitch / 2, crown_rise)) - math.atan2(crown_rise, side_pitch / 2)
    )
    lower = -math.degrees(math.atan2((side_pitch - foot_pitch) / 2, rise))
    outline = s3d.poly(
        [
            (-foot_pitch / 2, -h / 2),
            (foot_pitch / 2, -h / 2),
            s3d.arc(center=(foot_pitch / 2, foot_z), r=r, start=-90, end=lower),
            s3d.arc(center=(side_pitch / 2, side_z), r=r, start=lower, end=upper),
            s3d.arc(center=(0, top_z), r=crown_d / 2, start=upper, end=180 - upper),
            s3d.arc(center=(-side_pitch / 2, side_z), r=r, start=180 - upper, end=180 - lower),
            s3d.arc(center=(-foot_pitch / 2, foot_z), r=r, start=180 - lower, end=270),
        ]
    )
    plate_ob = s3d.extrude(name, outline, t, both=True)
    plate_ob = mounting_bores(plate_ob, bore_d, screw_d, top_z, side_z, foot_z, side_pitch, foot_pitch)
    return s3d.at(plate_ob, rx=90)


def mounting_bores(plate, bore_d, screw_d, top_z, side_z, foot_z, side_pitch, foot_pitch):
    s3d.hole(plate, bore_d, on=(0, top_z))
    s3d.hole(plate, screw_d, on=s3d.grid(2, 1, side_pitch).move(y=side_z))
    s3d.hole(plate, screw_d, on=s3d.grid(2, 1, foot_pitch).move(y=foot_z))
    return plate
