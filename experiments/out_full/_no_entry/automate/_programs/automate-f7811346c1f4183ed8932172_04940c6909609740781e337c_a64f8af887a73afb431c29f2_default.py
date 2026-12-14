import math
import sand3d as s3d


def hand_linkage_tool():
    fixed_handle = fixed_handle_body()
    central_linkage = linkage(fixed_handle, "central_linkage", x=84.48, y=27.45, z=195.95, rx=-90, ry=28.17)
    cam_lever = lever(central_linkage, "cam_lever", x=-50.3, y=117.6, z=-40, rx=180, rz=-15.87)
    moving_handle = handle(central_linkage, "moving_handle", x=-176.07, y=94.3, rx=180, rz=-13.17)
    return s3d.assembly("hand_linkage_tool", fixed_handle, central_linkage, cam_lever, moving_handle)


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    central_linkage = s3d.at(central_linkage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", central_linkage, frame, kind="continuous")
    return central_linkage


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cam_lever = s3d.at(cam_lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cam_lever, frame, kind="continuous")
    return cam_lever


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_handle = s3d.at(moving_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", moving_handle, frame, kind="continuous")
    return moving_handle


def fixed_handle_body():
    pivot_pin_1 = s3d.transform(pivot_pin("pivot_pin_1"), x=84.48, y=-0.05, z=195.95)
    handle_rod_2 = s3d.transform(handle_rod("handle_rod_2"), x=84.48, y=-0.05, z=195.95, ry=28.17)
    return s3d.group("fixed_handle", pivot_pin_1, handle_rod_2)


def central_linkage_body(name):
    central_linkage_piece = s3d.transform(
        linkage_bracket(f"{name}_piece"), x=-88.07, y=47.08, z=-27.5, rx=90, rz=-28.17
    )
    return s3d.group(name, central_linkage_piece)


def cam_lever_body(name):
    cam_lever_piece = s3d.transform(eccentric_cam(f"{name}_piece"), y=-35, z=-12.5, rx=-90)
    return s3d.group(name, cam_lever_piece)


def moving_handle_body(name):
    moving_handle_pivot_pin = s3d.transform(pivot_pin(f"{name}_pivot_pin"), z=27.5, rx=90)
    moving_handle_handle_rod = s3d.transform(handle_rod(f"{name}_handle_rod"), z=27.5, rx=90)
    return s3d.group(name, moving_handle_pivot_pin, moving_handle_handle_rod)


def eccentric_cam(name, w=80, d=75, h=150):
    thickness = d / 3
    head_r = w / 2
    tip_r = w / 8
    head_z = h / 2 - head_r
    tip_z = -h / 2 + tip_r
    outline = cam_outline(head_r, tip_r, head_z, tip_z)
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return add_shafts(plate, w / 2, thickness, head_z)


def cam_outline(head_r, tip_r, head_z, tip_z):
    angle = math.degrees(math.asin((head_r - tip_r) / (head_z - tip_z)))
    return s3d.poly(
        [
            s3d.arc(center=(0, head_z), r=head_r, start=-angle, end=180 + angle),
            s3d.arc(center=(0, tip_z), r=tip_r, start=180 + angle, end=360 - angle),
        ]
    )


def add_shafts(plate, diameter, length, height):
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(diameter), length, both=True), rx=90, y=length, z=height)
    rear = s3d.transform(s3d.copy(shaft), mirror="y")
    return s3d.join(plate, shaft, rear)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 55.0, both=True), rx=90)


def linkage_bracket(
    name,
    w=229.74,
    depth=55,
    h=220,
    lug_d=30,
    bore_d=20,
    big_bore=40,
    boss_d=60,
    cheek=15,
    bridge_bottom=55,
    eye_z=-0.08,
    bottom_z=-80,
):
    end_x = (w - lug_d) / 2
    half = make_cheek(name, end_x, eye_z, bottom_z, lug_d, boss_d, cheek, h)
    half = s3d.at(half, y=-(depth - cheek) / 2)
    other = s3d.transform(s3d.copy(half), mirror="y")
    ob = s3d.join(half, other)
    bridge = s3d.at(s3d.extrude("bridge", s3d.rect(lug_d, depth), h / 2 - bridge_bottom), z=bridge_bottom)
    ob = s3d.join(ob, bridge)
    ob = s3d.hole(ob, bore_d, on=s3d.Frame((0, 0, (bridge_bottom + h / 2) / 2), normal=(1, 0, 0)))
    return ob


def make_cheek(name, end_x, eye_z, bottom_z, lug_d, boss_d, thickness, height):
    r = lug_d / 2
    rb = boss_d / 2
    a = math.radians(30)
    lower = math.atan2(eye_z - bottom_z, end_x) - math.acos((rb - r) / math.hypot(end_x, eye_z - bottom_z))
    bx = rb * math.cos(lower)
    bz = bottom_z + rb * math.sin(lower)
    ex = end_x + r * math.cos(lower)
    ez = eye_z + r * math.sin(lower)
    tx = end_x - r * math.sin(a)
    tz = eye_z + r * math.cos(a)
    neck = tz - (tx - r) * math.tan(a)
    profile = s3d.poly(
        [
            (-r, height / 2),
            (r, height / 2),
            (r, neck),
            (tx, tz),
            s3d.arc(center=(end_x, eye_z), r=r, start=120, end=math.degrees(lower)),
            (bx, bz),
            s3d.arc(center=(0, bottom_z), r=rb, start=math.degrees(lower), end=-180 - math.degrees(lower)),
            (-ex, ez),
            s3d.arc(center=(-end_x, eye_z), r=r, start=-180 - math.degrees(lower), end=-300),
            (-r, neck),
        ]
    )
    ob = s3d.extrude(name, profile, thickness, both=True)
    ob = s3d.hole(ob, lug_d * 2 / 3, on=s3d.grid(2, 1, end_x * 2).move(y=eye_z))
    ob = s3d.hole(ob, boss_d * 2 / 3, on=(0, bottom_z))
    return s3d.at(ob, rx=90)


def handle_rod(name, width=30, depth=25, length=300, shaft_d=30, bore_d=20):
    stem_width = width * 2 / 3
    bar = s3d.extrude(name, s3d.rect(stem_width, depth), length, both=True)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(shaft_d), depth, both=True), rx=90)
    s3d.join(bar, boss)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), depth, both=True), rx=90)
    s3d.cut(bar, bore)
    return bar
