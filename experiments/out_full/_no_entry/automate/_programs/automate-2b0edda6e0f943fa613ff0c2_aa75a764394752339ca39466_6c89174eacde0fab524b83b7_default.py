import math
import sand3d as s3d


def part_b_assembly():
    frame_ = frame_body()
    bearing_carriage = carriage(frame_, "bearing_carriage", x=32.48, y=44.5, z=23.62, rx=-90, ry=60.03)
    opposite_side_plate = plate(frame_, "opposite_side_plate", x=32.48, y=62.46, z=23.62, rx=-90, ry=-29.97)
    outer_pulley = sliding_pulley(bearing_carriage, "outer_pulley", z=6.15, rx=-180)
    inner_pulley = sliding_pulley(outer_pulley, "inner_pulley", z=5.54, rx=-180, range=(0, 3.8))
    return s3d.assembly("part_b_assembly", frame_, bearing_carriage, opposite_side_plate, outer_pulley, inner_pulley)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_carriage = s3d.at(bearing_carriage_body(name), on=frame)
    return s3d.joint(f"{name}_slide", bearing_carriage, frame, kind="prismatic", range=(-107, 13))


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    opposite_side_plate = s3d.at(opposite_side_plate_body(name), on=frame)
    return s3d.joint(f"{name}_slide", opposite_side_plate, frame, kind="prismatic", range=(-118, 1))


def sliding_pulley(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 3.4)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pulley = s3d.at(pulley_body(name), on=frame)
    return s3d.joint(f"{name}_slide", pulley, frame, kind="prismatic", range=range)


def frame_body():
    crossbar_1 = s3d.transform(crossbar("frame_crossbar_1"), x=32.48, y=2.46, z=23.62, rz=90)
    crossbar_2 = s3d.transform(crossbar("frame_crossbar_2"), x=-32.45, y=2.46, z=136.25, rz=90)
    side_plate_1 = s3d.transform(side_plate("frame_side_plate_1"), x=8.68, y=-59.54, z=84.93, rx=180, ry=60.03)
    return s3d.group("frame", crossbar_1, crossbar_2, side_plate_1)


def bearing_carriage_body(name):
    piece = s3d.transform(bearing(f"{name}_piece"), x=0, y=0, z=2.5, ry=90)
    return s3d.group(name, piece)


def opposite_side_plate_body(name):
    piece = s3d.transform(side_plate(f"{name}_piece"), x=-10, y=-65, z=-4, rx=-90, rz=-90)
    return s3d.group(name, piece)


def pulley_body(name):
    piece = s3d.transform(pulley(f"{name}_piece"), x=0, y=0, z=0.85, rx=90)
    return s3d.group(name, piece)


def crossbar(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 120.0, both=True), ry=90)


def side_plate(name, w=150, t=6, h=40, skin=1.5, corner=7, pitch=40, rib_r=4.5, bore=10):
    outline = s3d.rect(w, h, r=corner)
    base = s3d.extrude(name, outline, skin)
    rim = s3d.extrude("rim", outline, t)
    s3d.pocket(rim, s3d.rect(w - 2 * skin, h - 2 * skin, r=corner - skin), depth=t - skin, on=rim.face("top"))
    base = s3d.join(base, rim)
    top = h / 2 - t
    bottom = -h / 2 + corner
    half = (top - bottom) / math.sqrt(3)
    tri = s3d.poly([(-half, top), (half, top), (0, bottom)], fillet=rib_r)
    frames = s3d.grid(3, 1, pitch)
    base = s3d.join(base, s3d.at(s3d.extrude("triangle ribs", tri, t), on=frames))
    s3d.pocket(base, s3d.offset(tri, -skin), on=s3d.grid(3, 1, pitch).move(z=t))
    uptri = s3d.poly([(-half, -top + skin), (half, -top + skin), (0, -bottom + skin)], fillet=rib_r)
    base = s3d.join(base, s3d.at(s3d.extrude("upward ribs", uptri, t), on=s3d.grid(2, 1, pitch)))
    s3d.pocket(base, s3d.offset(uptri, -skin), on=s3d.grid(2, 1, pitch).move(z=t))
    end = end_opening(w / 2 - bore, bottom, rib_r, t)
    base = s3d.join(base, end, s3d.transform(s3d.copy(end), mirror="x"))
    cut_end = end_profile(w / 2 - bore, bottom, rib_r)
    s3d.pocket(base, s3d.offset(cut_end, -skin), on=s3d.Frame((0, 0, t)))
    s3d.pocket(base, s3d.mirror(s3d.offset(cut_end, -skin)), on=s3d.Frame((0, 0, t)))
    bosses = s3d.at(s3d.cylinder("boss", bore + 2 * skin, t), on=s3d.grid(2, 1, w - 2 * bore).move(y=h / 2 - bore))
    base = s3d.join(base, bosses)
    s3d.hole(base, bore, depth=t - 1, on=s3d.grid(2, 1, w - 2 * bore).move(y=h / 2 - bore, z=t))
    return s3d.transform(s3d.at(base, rx=90, y=t / 2), mirror="y")


def end_profile(x, bottom, radius):
    return s3d.poly([(x - 16, bottom), (x + 8, bottom), (x + 8, bottom + 12), (x - 4, bottom + 18)], fillet=radius)


def end_opening(x, bottom, radius, depth):
    return s3d.extrude("end rib", end_profile(x, bottom, radius), depth)


def pulley(
    name, d=30, width=3.7, bore_d=16, counter_d=19.5, hub_d=23.5, hub_length=2.39, hub_center=0.66, flange_length=0.5
):
    r = d / 2
    b = bore_d / 2
    c = counter_d / 2
    h = hub_d / 2
    hub_start = hub_center - hub_length / 2
    profile = [
        (b, -width / 2),
        (b, -0.85),
        (c, -0.85),
        (c, width / 2),
        (h, width / 2),
        (h, hub_start),
        (r, -width / 2 + flange_length),
        (r, -width / 2),
    ]
    wheel = s3d.revolve(name, profile)
    return s3d.at(wheel, rx=-90)


def bearing(name):
    ob = s3d.extrude(name, s3d.circle(19.0), 5.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob, ry=90)
