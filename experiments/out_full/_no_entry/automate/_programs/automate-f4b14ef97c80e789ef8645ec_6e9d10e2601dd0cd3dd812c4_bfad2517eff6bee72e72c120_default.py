import math
import sand3d as s3d


def brake_assembly():
    brake_carrier = brake_carrier_body()
    brake_actuator = actuator(brake_carrier, "brake_actuator", x=-43.61, y=-1.55, z=15.47, rx=-90, ry=-15)
    return s3d.assembly("brake_assembly", brake_carrier, brake_actuator)


def actuator(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    brake_actuator = s3d.at(brake_actuator_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", brake_actuator, frame, kind="continuous")
    return brake_actuator


def brake_carrier_body():
    brake_lining_plate_piece = s3d.transform(
        brake_lining_plate("brake_lining_plate_piece"), x=-66.69, y=0.45, z=81.97, rx=180, rz=180
    )
    brake_lining_piece = s3d.transform(brake_lining("brake_lining_piece"), x=-79.88, y=0.45, z=80.14, rz=180)
    brake_backing_plate_piece = s3d.transform(brake_backing_plate("brake_backing_plate_piece"), x=61.8, y=-0.55, z=80.6)
    outer_brake_shoe_piece = s3d.transform(outer_brake_shoe("outer_brake_shoe_piece"), x=69.72, y=-0.55, z=80.6)
    inner_brake_shoe_piece = s3d.transform(inner_brake_shoe("inner_brake_shoe_piece"), x=75.25, y=0.45, z=62)
    brake_anchor_plate_piece = s3d.transform(
        brake_anchor_plate("brake_anchor_plate_piece"), x=-59.98, y=0.2, z=80.14, rz=180
    )
    return s3d.group(
        "brake_carrier",
        brake_lining_plate_piece,
        brake_lining_piece,
        brake_backing_plate_piece,
        outer_brake_shoe_piece,
        inner_brake_shoe_piece,
        brake_anchor_plate_piece,
    )


def brake_actuator_body(name):
    brake_actuator_brake_actuating_lever = s3d.transform(
        brake_actuating_lever(f"{name}_brake_actuating_lever"), x=4.37, y=-50.53, z=-7.47, rx=90
    )
    brake_actuator_stepped_pivot_pin = s3d.transform(stepped_pivot_pin(f"{name}_stepped_pivot_pin"), z=-1.5, rx=90)
    return s3d.group(name, brake_actuator_brake_actuating_lever, brake_actuator_stepped_pivot_pin)


def brake_lining_plate(
    name,
    width=51.36,
    depth=32,
    height=157.8,
    radius=90,
    wall=1.5,
    sweep=120,
    axis_x=-66.7,
    axis_z=1.83,
    hole_d=7.5,
    hole_x=-2.7,
    rib_radius=32,
    rib_depth=4,
    end_shift=-2,
):
    plate = curved_band(name, radius, wall, depth, sweep, -sweep / 2 + end_shift, axis_x, axis_z)
    plate = s3d.hole(plate, hole_d, on=(hole_x, 0))
    middle = curved_band("middle_rib", 0, rib_radius, rib_depth, 60, 150, 52.3, axis_z)
    top = curved_band("top_rib", 0, rib_radius, rib_depth, 40, 210, 12.82, 91.7)
    bottom = curved_band("bottom_rib", 0, rib_radius, rib_depth, 50, 100, 6.57, -91.94)
    ribs = s3d.join(middle, top, bottom)
    limit = curved_band("limit", 0, radius + wall, depth, sweep, -sweep / 2 + end_shift, axis_x, axis_z)
    ribs = s3d.intersect(ribs, limit)
    ribs = s3d.transform(ribs, y=(depth - rib_depth) / 2)
    partner = s3d.transform(s3d.copy(ribs), mirror="y")
    return s3d.join(plate, ribs, partner)


def curved_band(name, radius, wall, depth, sweep, start, x, z):
    profile = [(radius, -depth / 2), (radius + wall, -depth / 2), (radius + wall, depth / 2), (radius, depth / 2)]
    band = s3d.revolve(name, profile, angle=sweep)
    band = s3d.transform(band, rz=start)
    band = s3d.transform(band, rx=90)
    return s3d.transform(band, x=x, z=z)


def brake_lining(name, depth=32, height=135, inner_d=183, outer_d=196, center_x=-79.89, end_r=10):
    ri = inner_d / 2
    ro = outer_d / 2
    end_z = height / 2 - end_r
    end_x = center_x + math.sqrt((ro - end_r) ** 2 - end_z**2)
    outer_angle = math.degrees(math.atan2(end_z, end_x - center_x))
    inner_angle = math.degrees(math.asin(height / (2 * ri)))
    inner_x = center_x + math.sqrt(ri**2 - (height / 2) ** 2)
    profile = s3d.poly(
        [
            (inner_x, -height / 2),
            (end_x, -height / 2),
            s3d.arc(center=(end_x, -end_z), r=end_r, start=-90, end=-outer_angle),
            s3d.arc(center=(center_x, 0), r=ro, start=-outer_angle, end=outer_angle),
            s3d.arc(center=(end_x, end_z), r=end_r, start=outer_angle, end=90),
            (inner_x, height / 2),
            s3d.arc(center=(center_x, 0), r=ri, start=inner_angle, end=-inner_angle),
        ]
    )
    lining = s3d.extrude(name, profile, depth, both=True)
    return s3d.at(lining, rx=90)


def brake_backing_plate(name, w=56.42, t=2.5, h=154.08):
    outline = s3d.poly(
        [
            (-25, 65),
            (-20, 77),
            (-13, 77),
            (-2, 68),
            (8, 57),
            (17, 43),
            (23, 27),
            (27, 8),
            (28, -9),
            (24, -27),
            (17, -44),
            (8, -59),
            (-4, -72),
            (-15, -77),
            (-17, -70),
            (-15, -60),
            (-13, -54),
            (-13, -43),
            (-7, -43),
            (-5, -47),
            (-3, -45),
            (-3, -40),
            (-6, -37),
            (-14, -37),
            (-18, -40),
            (-19, -36),
            (-16, -32),
            (-8, -24),
            (-2, -13),
            (1, 0),
            (-1, 12),
            (-5, 28),
            (-10, 40),
            (-17, 47),
            (-23, 51),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, 7, on=[(2.54, 52.08), (16.21, 4.54)])
    s3d.hole(plate, 6.5, on=[(13.52, -20.28), (19.08, -15.24)])
    s3d.hole(plate, 5, on=[(-8.17, -43.95)])
    s3d.hole(plate, 7.5, on=[(8, -37.24)])
    return s3d.at(plate, rx=90)


def brake_actuating_lever(name, w=45.16, d=14.94, h=121.06, t=4):
    outline = s3d.poly(
        [
            s3d.arc(center=(-4.37, -50.53), r=10, start=180, end=360),
            s3d.arc(center=(26.79, -44.53), r=22, start=196, end=145),
            (4, -30),
            s3d.arc(center=(24.55, -16.06), r=21, start=220, end=150),
            s3d.arc(center=(-19.42, -2.27), r=26, start=-18, end=20),
            s3d.arc(center=(44.38, 19.1), r=42, start=210, end=140),
            (w / 2, 47),
            (w / 2, h / 2),
            (12.12, h / 2),
            s3d.arc(center=(12.12, 43.03), r=17.5, start=90, end=140),
            s3d.arc(center=(-4.37, -10.53), r=18, start=155, end=200),
            s3d.arc(center=(-12.58, -27.98), r=10, start=170, end=200),
            (-14.37, -50.53),
        ]
    )
    lever = s3d.at(s3d.extrude(name, outline, t, both=True), rx=90, y=d / 2 - t / 2)
    drill_eyes(lever, 10, 8.5)
    fork_tabs(lever, d, t, w / 2, h / 2)
    return lever


def drill_eyes(ob, lower, upper):
    s3d.hole(ob, lower, on=s3d.Frame((-4.37, 0, -50.53), normal=(0, 1, 0)))
    s3d.hole(ob, upper, on=s3d.Frame((10.24, 0, 53.45), normal=(0, 1, 0)))
    s3d.pocket(ob, s3d.rect(12, 4), on=s3d.Frame((20, 7.47, 53.45), normal=(0, 1, 0)))


def fork_tabs(ob, depth, t, xmax, zmax):
    tab = s3d.extrude("upper_tab", s3d.rect(t, depth), t, both=True)
    tab = s3d.at(tab, x=xmax - t / 2, z=zmax - t / 2)
    low = s3d.extrude("lower_tab", s3d.rect(t, depth), t, both=True)
    low = s3d.at(low, x=xmax - t, z=zmax - 11)
    return s3d.join(ob, tab, low)


def stepped_pivot_pin(name, d1=7, d2=9, d3=11, l1=3.75, l2=3.75, l3=2.5):
    shaft1 = s3d.at(s3d.extrude("shaft1", s3d.circle(d1), l1, both=True), y=3.125, rx=90)
    shaft2 = s3d.at(s3d.extrude("shaft2", s3d.circle(d2), l2, both=True), y=-0.625, rx=90)
    shaft3 = s3d.at(s3d.extrude("shaft3", s3d.circle(d3), l3, both=True), y=-3.75, rx=90)
    return s3d.join(shaft1, shaft2, shaft3)


def outer_brake_shoe(
    name,
    d=32,
    inner_d=180,
    wall=1.5,
    centre_x=-69.71,
    centre_z=-0.46,
    end_angle=62,
    rib_d=40,
    rib_wall=1,
    rib_depth=4,
    hole_d=7.5,
    hole_x=-17.71,
    middle_x=36.79,
    middle_z=7.71,
    lower_x=30,
    lower_z=-28,
    end_x=-4.29,
    end_z=-86.27,
):
    path = s3d.arc(center=(centre_x, centre_z), r=inner_d / 2 + wall / 2, start=-end_angle, end=end_angle)
    shoe = s3d.extrude(name, s3d.stroke(path, wall), d, both=True)
    shoe = s3d.at(shoe, rx=90)
    limit = s3d.at(
        s3d.extrude("rib_limit", s3d.circle(inner_d + wall * 2), d, both=True), rx=90, x=centre_x, z=centre_z
    )
    middle = rib_pair(rib_d, rib_wall, rib_depth, d, middle_x, middle_z)
    lower = rib_pair(rib_d, rib_wall, rib_depth, d, lower_x, lower_z)
    end = rib_pair(rib_d, rib_wall, rib_depth, d, end_x, end_z)
    top = s3d.transform(s3d.copy(end), mirror="z", z=2 * centre_z)
    ribs = s3d.intersect(s3d.join(middle, lower, end, top), limit)
    shoe = s3d.join(shoe, ribs)
    return mounting_holes(shoe, hole_d, hole_x)


def rib_pair(diameter, wall, depth, width, x, z):
    rib = s3d.extrude("rib", s3d.circle(diameter), depth, both=True)
    rib = s3d.hole(rib, diameter - 2 * wall)
    rib = s3d.at(rib, rx=90)
    frames = s3d.grid(1, 2, 0, width - depth)
    return s3d.join(*s3d.at(rib, on=frames, x=x, z=z))


def mounting_holes(shoe, diameter, x):
    return s3d.hole(shoe, diameter, on=s3d.Frame((x, 0, 0)))


def inner_brake_shoe(
    name, width=45.52, depth=32, height=113.62, outer_d=196, inner_d=183, lower_d=20, upper_d=16, center_z=18.14
):
    outer_r = outer_d / 2
    outline = shoe_outline(height, outer_r, inner_d / 2, lower_d / 2, upper_d / 2, width / 2 - outer_r, center_z)
    shoe = s3d.extrude(name, outline, depth, both=True)
    return s3d.at(shoe, rx=90)


def shoe_outline(height, outer_r, inner_r, lower_r, upper_r, cx, cz):
    low_z = -height / 2 + lower_r
    high_z = height / 2 - upper_r
    low_x = cx + math.sqrt((outer_r - lower_r) ** 2 - (low_z - cz) ** 2)
    high_x = cx + math.sqrt((outer_r - upper_r) ** 2 - (high_z - cz) ** 2)
    low_angle = math.degrees(math.atan2(low_z - cz, low_x - cx))
    high_angle = math.degrees(math.atan2(high_z - cz, high_x - cx))
    inner_low = math.degrees(math.asin((-height / 2 - cz) / inner_r))
    inner_high = math.degrees(math.asin((height / 2 - cz) / inner_r))
    return s3d.poly(
        [
            s3d.arc(center=(low_x, low_z), r=lower_r, start=-90, end=low_angle),
            s3d.arc(center=(cx, cz), r=outer_r, start=low_angle, end=high_angle),
            s3d.arc(center=(high_x, high_z), r=upper_r, start=high_angle, end=90),
            s3d.arc(center=(cx, cz), r=inner_r, start=inner_high, end=inner_low),
        ]
    )


def brake_anchor_plate(
    name,
    width=60.04,
    thickness=3.5,
    height=159,
    outer_radius=90,
    crown_radius=24,
    relief_radius=40,
    heel_radius=20,
    bore_d=7.5,
):
    profile = anchor_outline(width, height, outer_radius, crown_radius, relief_radius, heel_radius)
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = anchor_bores(plate, bore_d)
    return s3d.at(plate, rx=90)


def anchor_outline(width, height, outer_radius, crown_radius, relief_radius, heel_radius):
    return s3d.poly(
        [
            (-25.8, height / 2),
            (-17.5, height / 2),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=62, end=35.5),
            (12.1, 49.5),
            (16, 44),
            (18, 45.4),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=30.3, end=-30.5),
            (14.5, -44.1),
            (13, -53),
            (8, -59),
            (5.5, -57),
            (3, -65),
            s3d.arc(center=(-59.98, 0), r=outer_radius, start=-45.6, end=-62),
            (-23.92, -height / 2),
            s3d.arc(center=(-21.92, -75.5), r=4, start=-90, end=-180),
            (-25.92, -52),
            (-8, -44.8),
            (-8, -38.5),
            (-11.5, -38.5),
            s3d.arc(center=(-14, -37), r=3, start=-30, end=-210),
            s3d.arc(center=(-21.88, -22), r=heel_radius, start=-78, end=-2),
            (0.8, 12),
            s3d.arc(center=(-39.2, 12), r=relief_radius, start=0, end=57),
            s3d.arc(center=(-6.02, 65.9), r=crown_radius, start=-118, end=-214.5),
        ]
    )


def anchor_bores(plate, diameter):
    s3d.hole(plate, diameter, on=(-16.36, -64.66))
    return s3d.hole(plate, diameter, on=(13.1, -16.87))
