import math
import sand3d as s3d


def handwheel_assembly():
    shaft_carrier = shaft_carrier_body()
    wheel_carriage = carriage(shaft_carrier, "wheel_carriage", x=4.84, y=28.4, z=95.49, rx=102.18, ry=-19, rz=18.8)
    return s3d.assembly("handwheel_assembly", shaft_carrier, wheel_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_carriage = s3d.at(wheel_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", wheel_carriage, frame, kind="prismatic", range=(-95.6, 183.8))
    s3d.joint(f"{name}_spin", wheel_carriage, frame, kind="continuous")
    return wheel_carriage


def shaft_carrier_body():
    shaft_piece = s3d.transform(shaft("shaft_carrier_piece"), x=16.77, y=0.04, z=89.22, rx=11.51, ry=0, rz=22.81)
    return s3d.group("shaft_carrier", shaft_piece)


def wheel_carriage_body(name):
    wheel_carriage_piece = s3d.transform(handwheel(f"{name}_piece"), x=0, y=0, z=-12.7, rx=90, ry=0, rz=0)
    return s3d.group(name, wheel_carriage_piece)


def handwheel(
    name,
    diameter=152.77,
    thickness=25.4,
    bore_d=21.91,
    window_d=100.24,
    hub_d=35.83,
    vertical_half=9.7,
    horizontal_half=7.18,
    corner_r=6.35,
    groove_depth=7.62,
    groove_gap=0.5,
    edge_r=5.08,
):
    r = diameter / 2
    h = thickness / 2
    g = groove_gap / 2
    profile = s3d.poly(
        [
            (0, -h),
            (r, -h),
            (r, -g - groove_depth),
            (r - groove_depth, -g),
            (r - groove_depth, g),
            (r, g + groove_depth),
            (r, h),
            (0, h),
        ]
    )
    wheel = s3d.revolve(name, profile)
    opening = window_profile(window_d / 2, hub_d / 2, vertical_half, horizontal_half, corner_r)
    openings = s3d.mirror(s3d.mirror(opening, "x"), "y")
    s3d.pocket(wheel, openings, depth=thickness, on=s3d.Frame((0, 0, h)))
    relief = s3d.extrude("relief", s3d.circle(diameter), groove_gap, both=True)
    protected = s3d.extrude("web", s3d.offset(opening, edge_r * 2), groove_gap * 2, both=True)
    protected = s3d.join(protected, s3d.transform(s3d.copy(protected), mirror="x"))
    protected = s3d.join(protected, s3d.transform(s3d.copy(protected), mirror="y"))
    s3d.cut(relief, protected)
    s3d.cut(wheel, relief)
    s3d.hole(wheel, bore_d)
    return s3d.at(wheel, rx=90)


def window_profile(radius, hub, a, b, fillet_r):
    cx = math.sqrt((radius - fillet_r) ** 2 - (b + fillet_r) ** 2)
    cy = math.sqrt((radius - fillet_r) ** 2 - (a + fillet_r) ** 2)
    low = math.degrees(math.atan2(b + fillet_r, cx))
    high = math.degrees(math.atan2(cy, a + fillet_r))
    inner_low = math.degrees(math.asin(b / hub))
    inner_high = math.degrees(math.acos(a / hub))
    return s3d.poly(
        [
            (math.sqrt(hub**2 - b**2), b),
            (cx, b),
            s3d.arc(center=(cx, b + fillet_r), r=fillet_r, start=270, end=360 + low),
            s3d.arc(r=radius, start=low, end=high),
            s3d.arc(center=(a + fillet_r, cy), r=fillet_r, start=high, end=180),
            (a, math.sqrt(hub**2 - a**2)),
            s3d.arc(r=hub, start=inner_high, end=inner_low),
        ]
    )


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.78), 304.8, both=True), rx=90)
