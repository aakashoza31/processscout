import sand3d as s3d


def co2_dragster():
    chassis = chassis_body()
    front_right_wheel = front_wheel_axle(chassis, "front_right_wheel", x=18.91, y=70.17, z=20.63, ry=90, rz=-180)
    rear_right_wheel = rear_wheel_axle(chassis, "rear_right_wheel")
    front_left_wheel = front_wheel_axle(chassis, "front_left_wheel", x=-22.46, y=70.17, z=20.63, ry=90, range=(0, 42.3))
    rear_left_wheel = rear_wheel_axle(chassis, "rear_left_wheel", side=-1, range=(0, 38.7))
    return s3d.assembly("co2_dragster", chassis, front_right_wheel, rear_right_wheel, front_left_wheel, rear_left_wheel)


def front_wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 43.8)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel = s3d.at(wheel_body(name), on=frame)
    s3d.joint(f"{name}_slide", wheel, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def rear_wheel_axle(parent, name, side=1, range=(0, 43.8)):
    frame = s3d.local(parent, 40.49 * side, -95.18, 20.63, 0, -90 * side, 0)
    wheel = s3d.at(wheel_body_(name), on=frame)
    s3d.joint(f"{name}_slide", wheel, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", wheel, frame, kind="continuous")
    return wheel


def chassis_body():
    piece = s3d.transform(dragster_chassis("dragster_chassis"), x=-2.52, y=0.04, z=38.15)
    return s3d.group("chassis", piece)


def wheel_body(name):
    piece = s3d.transform(front_wheel(f"{name}_piece"), z=-6.67, rx=-90)
    return s3d.group(name, piece)


def wheel_body_(name):
    piece = s3d.transform(rear_wheel(f"{name}_piece"), z=10.79)
    return s3d.group(name, piece)


def dragster_chassis(
    name, w=42.86, length=239.66, h=55.66, radius=5.08, axle_d=3.17, socket_d=19.05, socket_depth=50.8
):
    back = -length / 2
    bottom = -27.04
    outline = s3d.poly(
        [
            (back, bottom),
            (length / 2, bottom),
            (length / 2, -19),
            (108, -13.5),
            (20, -0.87),
            (0, -0.87),
            (-52, 20.87),
            (back, bottom + h),
        ]
    )
    chassis = s3d.extrude(name, outline, w, both=True)
    chassis = s3d.at(chassis, rx=90, rz=90)
    chassis = s3d.fillet(chassis, radius)
    chassis = nose_shape(chassis, w, length, h, 57.95)
    chassis = rear_socket(chassis, socket_d, socket_depth, back, 4.09)
    chassis = axle_bores(chassis, axle_d, w, -95.22, 70.14, -17.52)
    return chassis


def nose_shape(ob, width, length, height, shoulder):
    half = width / 2
    tip = length / 2
    profile = s3d.poly(
        [
            (-half, -tip),
            (half, -tip),
            (half, shoulder),
            s3d.spline(
                [(half, shoulder), (half - radius_value(width), tip - width / 2), (0, tip)], tangents=((0, 1), (-1, 1))
            ),
            s3d.spline(
                [(0, tip), (-half + radius_value(width), tip - width / 2), (-half, shoulder)],
                tangents=((-1, -1), (0, -1)),
            ),
            (-half, -tip),
        ]
    )
    tool = s3d.extrude("nose envelope", profile, height * 2, both=True)
    return s3d.intersect(ob, tool)


def radius_value(width):
    return width / 2 / 2 / 2


def rear_socket(ob, diameter, depth, back, height):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.Frame((0, back, height), (0, -1, 0)))


def axle_bores(ob, diameter, width, rear, front, height):
    return s3d.hole(
        ob,
        diameter,
        on=[s3d.Frame((width / 2, rear, height), (1, 0, 0)), s3d.Frame((width / 2, front, height), (1, 0, 0))],
    )


def front_wheel(
    name,
    diameter=34.32,
    width=13.34,
    rim_width=4.48,
    recess_d=23.03,
    lip=0.51,
    hub_d=6.25,
    bore_d=3.38,
    boss_d=11.33,
    tip_d=4.8,
    hole_d=3.76,
    pitch_r=8.59,
    hole_phase=-4,
    rivet_d=0.65,
):
    front = width / 2 - 1.11
    back = front - rim_width
    web = rim_width - 2 * lip
    wheel = rounded_rim(name, diameter, recess_d, rim_width)
    s3d.at(wheel, rx=-90, y=back)
    plate = s3d.at(s3d.cylinder("web", recess_d + lip / 2, web), rx=-90, y=back + lip)
    s3d.join(wheel, plate)
    sleeve = s3d.at(s3d.cylinder("sleeve", hub_d, back + lip + width / 2), rx=-90, y=-width / 2)
    boss = s3d.at(s3d.cylinder("boss", boss_d, lip), rx=-90, y=front - lip)
    tip = s3d.at(s3d.cylinder("tip", tip_d, width / 2 - front), rx=-90, y=front)
    s3d.join(wheel, sleeve, boss, tip)
    perforate(wheel, hole_d, pitch_r, back + lip, web, hole_phase)
    s3d.hole(wheel, bore_d, depth=10.13, on=s3d.Frame((0, -width / 2, 0), normal=(0, -1, 0)))
    hub_rivets(wheel, rivet_d, (tip_d + boss_d) / 4, front, lip)
    return wheel


def rounded_rim(name, diameter, recess_d, width):
    radius = width / 2
    root = diameter / 2 - radius
    profile = s3d.poly(
        [
            (recess_d / 2, 0),
            (root, 0),
            s3d.arc(center=(root, radius), r=radius, start=270, end=450),
            (recess_d / 2, width),
        ]
    )
    return s3d.revolve(name, profile)


def perforate(wheel, diameter, radius, back, depth, phase):
    frames = s3d.ring(8, radius, start=phase, on=s3d.Frame((0, back + depth, 0), normal=(0, 1, 0)))
    s3d.hole(wheel, diameter, depth=depth, on=frames)


def hub_rivets(wheel, diameter, radius, front, height):
    frames = s3d.ring(8, radius, on=s3d.Frame((0, front, 0), normal=(0, 1, 0)))
    studs = s3d.at(s3d.cylinder("rivet", diameter, height), on=frames)
    s3d.join(wheel, studs)


def rear_wheel(
    name,
    diameter=38.1,
    hub_d=21.59,
    height=21.59,
    wall=1.27,
    rim_height=15.875,
    stem_d=5.08,
    stem_length=7.62,
    bolt_d=3.81,
    bolt_radius=6.35,
):
    bottom = -height / 2
    floor = bottom + wall
    top = height / 2
    web_top = top - stem_length
    web_bottom = web_top - wall
    rim_top = bottom + rim_height
    outer = diameter / 2
    hub = hub_d / 2
    stem = stem_d / 2
    profile = s3d.poly(
        [
            (wall, web_bottom),
            (hub - wall, web_bottom),
            (hub - wall, floor),
            s3d.arc(center=(hub, floor), r=wall, start=180, end=270),
            (outer - wall, bottom),
            s3d.arc(center=(outer - wall, floor), r=wall, start=270, end=360),
            (outer, rim_top),
            (outer - wall, rim_top),
            (outer - wall, floor),
            (hub, floor),
            (hub, web_top),
            (stem, web_top),
            (stem, top),
            (stem - wall, top),
            (wall, web_bottom),
        ]
    )
    wheel = s3d.revolve(name, profile)
    return web_holes(wheel, bolt_d, bolt_radius, web_top, wall)


def web_holes(wheel, diameter, radius, z, thickness):
    return s3d.hole(wheel, diameter, depth=thickness, on=s3d.ring(6, radius).move(z=z))
