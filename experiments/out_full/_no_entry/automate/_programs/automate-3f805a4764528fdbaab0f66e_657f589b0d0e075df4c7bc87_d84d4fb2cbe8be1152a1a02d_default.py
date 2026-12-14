import math
import sand3d as s3d


def vertical_locker_lock():
    housing = housing_body()
    sliding_pin = pin(housing, "sliding_pin", x=-16.53, y=-0.82, z=43.66, rx=180)
    rotating_latch = latch(sliding_pin, "rotating_latch", z=5)
    return s3d.assembly("vertical_locker_lock", housing, sliding_pin, rotating_latch)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_pin = s3d.at(sliding_pin_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_slide", pivot_pin, frame, kind="prismatic", range=(-0.1, 3.7))
    return pivot_pin


def latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    locking_latch = s3d.at(rotating_latch_body(f"{name}_piece"), on=frame)
    s3d.joint(f"{name}_spin", locking_latch, frame, kind="continuous")
    return locking_latch


def housing_body():
    lock_housing_piece = s3d.transform(lock_housing("housing_lock_housing"), x=-0.03, y=-0.82, z=21.9)
    return s3d.group("housing", lock_housing_piece)


def sliding_pin_body(name):
    pivot_pin_piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=20)
    return s3d.group(name, pivot_pin_piece)


def rotating_latch_body(name):
    locking_latch_piece = s3d.transform(locking_latch(f"{name}_piece"), x=4.89, y=-7.01, z=15, rx=180)
    return s3d.group(name, locking_latch_piece)


def lock_housing(
    name,
    w=40.05,
    d=33,
    h=43.8,
    ear_d=9,
    ear_x=-15.53,
    bottom_land=8.8,
    top_land=5,
    upper_bore=26.5,
    lower_bore=29,
    step=1.9,
    relief_low=17.6,
    relief_high=14,
    relief_length=15,
    pin_d=3,
    pin_x=-16.5,
):
    cx = w / 2 - d / 2
    lower = ring_land(name, cx, d, lower_bore, bottom_land, -h / 2)
    lower_ear = s3d.at(s3d.cylinder("lower ear", ear_d, bottom_land), x=ear_x, z=-h / 2)
    lower = s3d.join(lower, lower_ear)
    lower = s3d.hole(lower, pin_d, on=s3d.Frame((pin_x, 0, -h / 2 + bottom_land)))
    bottom_slot = ring_land("lower slot", cx, d, lower_bore, relief_length, -h / 2 + bottom_land)
    bottom_slot = s3d.hole(bottom_slot, relief_low, on=s3d.Frame((pin_x, 0, step)))
    top_slot = ring_land("upper slot", cx, d, upper_bore, relief_length, step)
    top_slot = s3d.hole(top_slot, relief_high, on=s3d.Frame((pin_x, 0, h / 2 - top_land)))
    upper = ring_land("top land", cx, d, upper_bore, top_land, h / 2 - top_land)
    upper_ear = s3d.at(s3d.cylinder("upper ear", ear_d, top_land), x=ear_x, z=h / 2 - top_land)
    upper = s3d.join(upper, upper_ear)
    upper = s3d.hole(upper, pin_d, on=s3d.Frame((pin_x, 0, h / 2)))
    return s3d.join(lower, bottom_slot, top_slot, upper)


def ring_land(name, x, outer_d, bore_d, length, z):
    ob = s3d.at(s3d.cylinder(name, outer_d, length), x=x, z=z)
    return s3d.hole(ob, bore_d, on=s3d.Frame((x, 0, z + length)))


def locking_latch(name, w=16.77, d=22.18, h=30, bore_d=3, heel_r=2.245, nose_r=1.75, shoulder_r=2):
    outline = latch_outline(w, d, heel_r, nose_r, shoulder_r)
    latch = s3d.extrude(name, outline, h, both=True)
    latch = lower_relief(latch, h, shoulder_r)
    return drill_pivot(latch, bore_d)


def latch_outline(w, d, heel_r, nose_r, shoulder_r):
    heel = (-6.14, -8.61)
    shoulder = (0.89, -8.85)
    upper = (shoulder[0], -5.01)
    neck = (11.53, -5.82)
    tip = (6.63, 9.34)
    outer = (0.21, -7.01)
    back = (-11.2, 8.49)
    outer_r = outer[0] + w / 2
    dx = back[0] - outer[0]
    dy = back[1] - outer[1]
    tangent = math.degrees(math.atan2(dy, dx))
    back_r = math.hypot(dx, dy) - outer_r
    neck_r = 26.84 / 2
    neck_end = 125.5
    neck_start = 90 + math.degrees(math.acos((upper[1] + shoulder_r - neck[1]) / neck_r))
    return s3d.poly(
        [
            (outer[0] - outer_r, outer[1]),
            s3d.arc(center=heel, r=heel_r, start=180, end=270),
            s3d.arc(center=shoulder, r=shoulder_r, start=270, end=360),
            s3d.arc(center=upper, r=shoulder_r, start=0, end=90),
            s3d.arc(center=neck, r=neck_r, start=neck_start, end=neck_end),
            s3d.arc(center=tip, r=nose_r, start=neck_end - 180, end=136.6),
            s3d.arc(center=back, r=back_r, start=-43.4, end=tangent - 180),
            s3d.arc(center=outer, r=outer_r, start=tangent, end=180),
        ]
    )


def lower_relief(ob, h, r):
    profile = s3d.poly(
        [
            (-1.6, -10.855),
            s3d.spline(
                [(-1.6, -10.855), (0.8, -10.55), (1.55, -8.5), (1.6, -6.9), (1.3, -4.7), (0.8, -3.4), (-1.6, -3.01)],
                tangents=((1, 0), (-1, 0)),
            ),
            (4, -3.01),
            (4, -10.855),
        ]
    )
    tool = s3d.at(s3d.extrude("lower relief", profile, h / 2), z=-h / 2)
    return s3d.cut(ob, tool)


def drill_pivot(ob, d):
    return s3d.hole(ob, d, on=(-4.89, -7.01))


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 40.0, both=True))
