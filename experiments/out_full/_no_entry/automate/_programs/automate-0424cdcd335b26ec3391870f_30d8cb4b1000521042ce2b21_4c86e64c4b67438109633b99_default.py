import math
import sand3d as s3d


def three_wheel_mechanism():
    root_wheel = root_wheel_body()
    support_bracket = wheel_support(root_wheel, "support_bracket", x=39.99, y=-0.02, z=10.52)
    left_spoked_wheel = spinning_spoked_wheel(support_bracket, "left_spoked_wheel", x=-80, rx=-180, rz=-12.66)
    web_handwheel_carrier = handwheel_carrier(support_bracket, "web_handwheel_carrier", x=-80, z=54, rx=-180, rz=-90)
    right_spoked_wheel = spinning_spoked_wheel(support_bracket, "right_spoked_wheel", rx=180, rz=-90)
    return s3d.assembly(
        "three_wheel_mechanism",
        root_wheel,
        support_bracket,
        left_spoked_wheel,
        web_handwheel_carrier,
        right_spoked_wheel,
    )


def wheel_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_bracket = s3d.at(support_bracket_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", support_bracket, frame, kind="continuous")
    return support_bracket


def spinning_spoked_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spoked_wheel = s3d.at(spoked_wheel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spoked_wheel, frame, kind="continuous")
    return spoked_wheel


def handwheel_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    web_handwheel = s3d.at(web_handwheel_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", web_handwheel, frame, kind="continuous")
    return web_handwheel


def root_wheel_body():
    spoked_wheel_1 = s3d.transform(spoked_wheel("spoked_wheel_1"), x=39.99, y=-0.02, z=68.52, rx=0, ry=90, rz=180)
    return s3d.group("root_wheel", spoked_wheel_1)


def support_bracket_body(name):
    support_bracket_piece = s3d.transform(mounting_bracket(f"{name}_piece"), x=-40, y=0, z=27, rx=0, ry=0, rz=0)
    return s3d.group(name, support_bracket_piece)


def spoked_wheel_body(name):
    spoked_wheel_piece = s3d.transform(spoked_wheel(f"{name}_piece"), x=0, y=0, z=4, rx=0, ry=90, rz=90)
    return s3d.group(name, spoked_wheel_piece)


def web_handwheel_carrier_body(name):
    web_handwheel_carrier_piece = s3d.transform(web_handwheel(f"{name}_piece"), x=0, y=0, z=-4, rx=90, ry=0, rz=90)
    return s3d.group(name, web_handwheel_carrier_piece)


def spoked_wheel(name, diameter=34.1, width=8, bore=6, rim_thickness=2, hub_diameter=10, hole_diameter=8, hole_count=5):
    web = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim_thickness), z=-width / 2)
    web = web_holes(web, hole_diameter, hole_count, hub_diameter)
    rim = s3d.at(s3d.extrude("rim", s3d.circle(diameter), width - rim_thickness), z=-width / 2 + rim_thickness)
    rim = s3d.hole(rim, diameter - 2 * rim_thickness, on=rim.face("top"))
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_diameter), width - rim_thickness), z=-width / 2 + rim_thickness)
    hub = hub_chamfer(hub, (hub_diameter - hole_diameter) / 2)
    wheel = s3d.join(web, rim, hub)
    wheel = s3d.hole(wheel, bore, on=s3d.bbox(wheel, "+Z"))
    return s3d.transform(wheel, ry=90)


def web_holes(web, diameter, count, radius):
    return s3d.hole(web, diameter, on=s3d.ring(count, radius, start=180, on=web.face("top")))


def hub_chamfer(hub, size):
    return s3d.chamfer(hub, size, edges="top", angle=45)


def mounting_bracket(
    name,
    w=140,
    t=5,
    h=75,
    web=20,
    arm_pitch=80,
    arm_w=10,
    shoulder=25,
    radius=5,
    rim=2,
    relief=3,
    pin_d=5,
    bore_d=6,
    bore_pitch=25,
    bore_center=-27.5,
):
    plate = s3d.extrude(name, bracket_outline(w, web, arm_pitch, arm_w, shoulder, radius), t, both=True)
    inner = bracket_outline(w - 2 * rim, web - 2 * rim, arm_pitch, arm_w - 2 * rim, shoulder - rim, radius + rim)
    s3d.pocket(plate, inner, depth=relief, on=plate.face("top"))
    rib = s3d.extrude("horizontal rib", s3d.rect(w, 2 * rim), t, both=True)
    cross = s3d.extrude("vertical rib", s3d.rect(2 * rim, web), t, both=True)
    s3d.join(plate, rib, cross)
    boss = s3d.extrude("bore bosses", s3d.circle(bore_d + 2 * rim), t, both=True)
    frames = s3d.grid(2, 1, bore_pitch, on=s3d.Frame((bore_center, 0, 0)))
    s3d.join(plate, s3d.at(boss, on=frames))
    s3d.hole(plate, bore_d, on=s3d.grid(2, 1, bore_pitch, on=s3d.Frame((bore_center, 0, t / 2))))
    plate = s3d.at(plate, rx=90)
    pin = s3d.at(s3d.cylinder("pin", pin_d, h / 2 - shoulder), x=arm_pitch / 2, z=shoulder)
    twin = s3d.transform(s3d.copy(pin), mirror="x")
    lower = s3d.transform(s3d.copy(pin), mirror="z")
    lower_twin = s3d.transform(s3d.copy(twin), mirror="z")
    s3d.join(plate, pin, twin, lower, lower_twin)
    return plate


def bracket_outline(w, web, pitch, arm, shoulder, r):
    a = pitch / 2
    b = web / 2
    left = a - arm / 2 - r
    right = a + arm / 2 + r
    return s3d.poly(
        [
            (-w / 2, -b),
            (-right, -b),
            s3d.arc(center=(-right, -b - r), r=r, start=90, end=0),
            (-a - arm / 2, -shoulder),
            (-a + arm / 2, -shoulder),
            (-a + arm / 2, -b - r),
            s3d.arc(center=(-left, -b - r), r=r, start=180, end=90),
            (left, -b),
            s3d.arc(center=(left, -b - r), r=r, start=90, end=0),
            (a - arm / 2, -shoulder),
            (a + arm / 2, -shoulder),
            (a + arm / 2, -b - r),
            s3d.arc(center=(right, -b - r), r=r, start=180, end=90),
            (w / 2, -b),
            (w / 2, b),
            (right, b),
            s3d.arc(center=(right, b + r), r=r, start=270, end=180),
            (a + arm / 2, shoulder),
            (a - arm / 2, shoulder),
            (a - arm / 2, b + r),
            s3d.arc(center=(left, b + r), r=r, start=0, end=-90),
            (-left, b),
            s3d.arc(center=(-left, b + r), r=r, start=270, end=180),
            (-a + arm / 2, shoulder),
            (-a - arm / 2, shoulder),
            (-a - arm / 2, b + r),
            s3d.arc(center=(-right, b + r), r=r, start=0, end=-90),
            (-w / 2, b),
        ]
    )


def web_handwheel(
    name,
    d=34.1,
    width=8,
    web_t=2.5,
    bore=6,
    rim_inner=29.58,
    hub_d=10.4,
    hole_d=2.5,
    hole_r=6.7,
    scallop_d=5,
    scallop_r=14.39,
    slot_l=3.2,
    slot_w=1.1,
    slot_r=10,
):
    rim = s3d.revolve(
        name,
        s3d.poly(
            [(rim_inner / 2, width / 2), (d / 2, width / 2), (d / 2, -width / 2), (rim_inner / 2 + 0.35, -width / 2)]
        ),
    )
    web = s3d.extrude("web", s3d.circle(rim_inner), web_t)
    web = s3d.at(web, z=width / 2 - web_t)
    web = web_pattern(web, hole_d, hole_r, scallop_d, scallop_r, slot_l, slot_w, slot_r, width)
    hub = s3d.extrude("hub", s3d.circle(hub_d), width - web_t)
    hub = s3d.at(hub, z=-width / 2)
    wheel = s3d.join(rim, web, hub)
    s3d.hole(wheel, bore)
    return s3d.at(wheel, rx=90)


def web_pattern(web, hole_d, hole_r, scallop_d, scallop_r, slot_l, slot_w, slot_r, width):
    count = 10
    phase = 180 / count
    spread = phase / 4
    s3d.hole(web, hole_d, on=s3d.ring(count, hole_r, start=phase))
    s3d.hole(web, scallop_d, on=s3d.ring(count, scallop_r, start=phase))
    tool = s3d.extrude("slot", s3d.slot(slot_l, slot_w), width, both=True)
    tool = s3d.at(tool, x=slot_r)
    other = s3d.copy(tool)
    s3d.cut(web, s3d.at(tool, on=s3d.ring(count, 0, start=phase - spread)))
    return s3d.cut(web, s3d.at(other, on=s3d.ring(count, 0, start=phase + spread)))
