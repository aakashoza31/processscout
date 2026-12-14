import math

import sand3d as s3d


def latch_linkage_alone():
    b0 = latch_linkage_body()
    return s3d.assembly("latch_linkage_alone", b0)


def latch_linkage_body():
    return s3d.group(
        "latch_linkage_body",
        s3d.transform(latch_linkage("latch_linkage"), x=0, y=0, z=10.1, rx=0, ry=0, rz=0),
    )


def latch_linkage(
    name,
    w=13.72,
    d=20.09,
    h=20.2,
    hub_d=8,
    rear_d=3.8,
    tip_d=2.32,
    pin_d=2.8,
    socket=3.2,
    shaft_l=18,
    cap_t=2,
):
    hub_x = w / 2 - hub_d / 2
    hub_y = 1.31
    rear_x = -1.49
    rear_y = d / 2 - rear_d / 2
    tip_x = -w / 2 + tip_d / 2
    tip_y = -d / 2 + tip_d / 2
    low = -h / 2 + h - shaft_l
    high = h / 2
    ob = s3d.at(s3d.extrude(name, s3d.circle(hub_d), shaft_l), x=hub_x, y=hub_y, z=low)
    rear = s3d.at(s3d.extrude("rear", s3d.circle(rear_d), shaft_l), x=rear_x, y=rear_y, z=low)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(tip_d), shaft_l), x=tip_x, y=tip_y, z=low)
    s3d.join(ob, rear, tip)
    add_arm_caps(ob, hub_x, hub_y, hub_d, rear_x, rear_y, rear_d, low, high, cap_t)
    add_arm_caps(ob, hub_x, hub_y, hub_d, tip_x, tip_y, tip_d, low, high, cap_t)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), h - shaft_l), x=hub_x, y=hub_y, z=-h / 2)
    s3d.join(ob, pin)
    s3d.pocket(ob, s3d.rect(socket, socket), depth=h / 2 - 0.1, on=s3d.Frame((hub_x, hub_y, high)))
    return ob


def add_arm_caps(ob, x, y, diam, x2, y2, diam2, low, high, t):
    dx = x2 - x
    dy = y2 - y
    distance = math.hypot(dx, dy)
    direction = math.degrees(math.atan2(dy, dx))
    spread = math.degrees(math.acos((diam - diam2) / (2 * distance)))
    a = direction - spread
    b = direction + spread
    outline = s3d.poly(
        [
            s3d.arc(center=(x, y), r=diam / 2, start=b, end=a + 360),
            s3d.arc(center=(x2, y2), r=diam2 / 2, start=a, end=b),
        ]
    )
    cap = s3d.at(s3d.extrude("cap", outline, t), z=low)
    upper = s3d.transform(s3d.copy(cap), z=high - t - low)
    s3d.join(ob, cap, upper)
