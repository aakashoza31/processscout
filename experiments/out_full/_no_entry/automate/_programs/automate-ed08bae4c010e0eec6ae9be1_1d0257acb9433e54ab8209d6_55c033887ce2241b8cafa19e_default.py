import math
import sand3d as s3d


def spinner():
    spinner_housing = spinner_housing_body()
    rotor = spinning_rotor(spinner_housing, "rotor", x=0.02, y=-0.02, z=7.05, rz=73.5)
    return s3d.assembly("spinner", spinner_housing, rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def spinner_housing_body():
    bearing = s3d.transform(bearing_part("bearing"), x=0.02, y=-0.02, z=7.05)
    ball_1 = s3d.transform(bearing_ball("bearing_ball_1"), x=-0.97, y=37.97, z=7.05, rz=-160.5)
    cap_bottom = s3d.transform(spinner_cap_bottom("spinner_cap_bottom"), x=0.02, y=-0.02, z=2.98)
    ball_2 = s3d.transform(bearing_ball("bearing_ball_2"), x=35.84, y=12.66, z=7.05, rz=127.5)
    ball_3 = s3d.transform(bearing_ball("bearing_ball_3"), x=23.15, y=-30.17, z=7.05, rz=55.5)
    cap_top = s3d.transform(spinner_cap_top("spinner_cap_top"), x=0.02, y=-0.02, z=11.12)
    ball_5 = s3d.transform(bearing_ball("bearing_ball_5"), x=-36.41, y=10.77, z=7.05, rz=-88.5)
    return s3d.group("spinner_housing", bearing, ball_1, cap_bottom, ball_2, ball_3, cap_top, ball_5)


def rotor_body(name):
    spinner = spinner_body(f"{name}_spinner_body")
    ball = s3d.transform(bearing_ball(f"{name}_bearing_ball"), x=-36.14, y=11.74, rz=-90)
    return s3d.group(name, spinner, ball)


def bearing_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(22.0), 7.1, both=True))


def bearing_ball(name, d=8):
    return s3d.at(s3d.sphere(name, d), z=-d / 2)


def spinner_body(
    name,
    diameter=89,
    thickness=11,
    arc_d=92.48,
    offset=13.24,
    notch_d=19.59,
    notch_x=14.64,
    notch_y=40.22,
    bolt_d=8,
    pitch=38,
    bore=22,
    recess=62,
    depth=4,
    hub=27,
    hub_height=2.05,
    crown=69.77,
    cone_angle=70,
):
    outline = spinner_sector(arc_d / 2, offset, notch_d / 2, notch_x, notch_y)
    sector = s3d.extrude(name, outline, thickness, both=True)
    copies = s3d.at(sector, on=s3d.ring(5, 0))
    plate = s3d.join(copies[0], copies[1:])
    plate = conical_rim(plate, diameter, thickness, crown, cone_angle)
    s3d.hole(plate, bolt_d, on=s3d.ring(5, pitch, start=90))
    s3d.hole(plate, bore)
    recess_ring(plate, recess, hub, depth, plate.face("top"))
    recess_ring(plate, recess, hub, depth, plate.face("bottom"))
    s3d.pocket(plate, s3d.circle(hub), depth=depth - hub_height, on=s3d.local(plate, z=thickness / 2))
    s3d.pocket(plate, s3d.circle(hub), depth=depth - hub_height, on=s3d.local(plate, z=-thickness / 2, rx=180))
    return plate


def spinner_sector(radius, offset, notch_r, nx, ny):
    step = 360 / 5
    cx = offset * math.cos(math.radians(step))
    cy = -offset * math.sin(math.radians(step))
    a = circle_cross(offset, 0, radius, nx, ny, notch_r, 1)
    b = circle_cross(cx, cy, radius, nx, ny, notch_r, 1)
    bx = b[0] * math.cos(math.radians(step)) - b[1] * math.sin(math.radians(step))
    by = b[0] * math.sin(math.radians(step)) + b[1] * math.cos(math.radians(step))
    start = math.degrees(math.atan2(by, bx - offset))
    end = math.degrees(math.atan2(a[1], a[0] - offset))
    ns = math.degrees(math.atan2(a[1] - ny, a[0] - nx))
    ne = math.degrees(math.atan2(b[1] - ny, b[0] - nx))
    if ne < ns:
        ne += 360
    return s3d.poly(
        [
            (0, 0),
            (bx, by),
            s3d.arc(center=(offset, 0), r=radius, start=start, end=end),
            s3d.arc(center=(nx, ny), r=notch_r, start=ns, end=ne),
            (0, 0),
        ]
    )


def circle_cross(x, y, r, nx, ny, nr, side):
    dx, dy = nx - x, ny - y
    distance = math.hypot(dx, dy)
    along = (r * r - nr * nr + distance * distance) / (2 * distance)
    across = math.sqrt(r * r - along * along) * side
    return (x + (along * dx - across * dy) / distance, y + (along * dy + across * dx) / distance)


def recess_ring(ob, diameter, hub, depth, frame):
    tool = s3d.extrude("annular_recess", s3d.circle(diameter), depth)
    s3d.hole(tool, hub)
    return s3d.cut(ob, s3d.at(tool, on=frame, rx=180))


def conical_rim(ob, diameter, thickness, crown, angle):
    half = thickness / 2
    shoulder = half - (diameter - crown) / 2 / math.tan(math.radians(angle))
    tool = s3d.revolve(
        "rim_envelope",
        s3d.poly(
            [
                (0, -half),
                (crown / 2, -half),
                (diameter / 2, -shoulder),
                (diameter / 2, shoulder),
                (crown / 2, half),
                (0, half),
            ]
        ),
    )
    return s3d.intersect(ob, tool)


def spinner_cap_bottom(
    name,
    diameter=59.4,
    thickness=5.96,
    pin_diameter=11.6,
    rim_chamfer=1,
    underside_diameter=54.03,
    recess_diameter=32,
    recess_fillet=2,
    recess_floor=-0.48,
    rim_top=0.57,
    boss_top_diameter=7.2,
    boss_shoulder_diameter=8.37,
    boss_base_diameter=9.07,
    boss_shoulder_z=2.48,
):
    radius = diameter / 2
    bottom = -thickness / 2
    top = thickness / 2
    rim_low = rim_top - rim_chamfer * 2
    recess_radius = recess_diameter / 2
    profile = s3d.poly(
        [
            (0, bottom),
            (underside_diameter / 2, bottom),
            (radius, rim_low),
            (radius, rim_top - rim_chamfer),
            (radius - rim_chamfer, rim_top),
            (recess_radius, rim_top),
            s3d.arc(center=(recess_radius, rim_top - recess_fillet), r=recess_fillet, start=90, end=150),
            (recess_radius - recess_fillet, recess_floor),
            (pin_diameter / 2, recess_floor),
            (pin_diameter / 2, recess_floor + rim_chamfer),
            (boss_base_diameter / 2, recess_floor + rim_chamfer),
            (boss_shoulder_diameter / 2, boss_shoulder_z),
            (boss_top_diameter / 2, top),
            (0, top),
        ]
    )
    return s3d.revolve(name, profile)


def spinner_cap_top(
    name,
    diameter=59.4,
    thickness=5.96,
    boss_d=11.6,
    recess_d=32,
    rim_chamfer=1,
    top_d=54.03,
    web_z=0.48,
    underside_z=-0.57,
    boss_step_z=-0.52,
    tip_d=7.2,
    shoulder_d=8.37,
    neck_d=9.07,
    shoulder_z=-2.48,
):
    r = diameter / 2
    top = thickness / 2
    cap = s3d.revolve(
        name,
        [
            (0, -top),
            (tip_d / 2, -top),
            (shoulder_d / 2, shoulder_z),
            (neck_d / 2, boss_step_z),
            (boss_d / 2, boss_step_z),
            (boss_d / 2, web_z),
            (recess_d / 2 - 2, web_z),
            (recess_d / 2 - 1, underside_z),
            (r - rim_chamfer, underside_z),
            (r, underside_z + rim_chamfer),
            (top_d / 2, top),
            (0, top),
        ],
    )
    return chef_engraving(cap, diameter, top, rim_chamfer)


def chef_engraving(ob, diameter, top, depth):
    outline = [
        (239, 207),
        (214, 185),
        (204, 164),
        (202, 149),
        (198, 159),
        (197, 185),
        (187, 194),
        (168, 191),
        (162, 177),
        (164, 159),
        (155, 175),
        (155, 191),
        (159, 201),
        (150, 198),
        (147, 173),
        (142, 191),
        (143, 204),
        (120, 192),
        (109, 168),
        (111, 145),
        (125, 128),
        (150, 124),
        (157, 144),
        (168, 151),
        (167, 134),
        (177, 111),
        (197, 99),
        (224, 95),
        (250, 101),
        (274, 120),
        (284, 141),
        (284, 158),
        (280, 169),
        (296, 159),
        (301, 141),
        (303, 127),
        (321, 134),
        (334, 152),
        (337, 170),
        (329, 190),
        (316, 200),
        (275, 220),
        (302, 219),
        (330, 209),
        (350, 191),
        (360, 165),
        (357, 140),
        (347, 126),
        (325, 116),
        (306, 112),
        (285, 94),
        (264, 80),
        (239, 72),
        (213, 70),
        (183, 80),
        (164, 96),
        (150, 104),
        (129, 104),
        (106, 115),
        (92, 131),
        (86, 153),
        (90, 181),
        (104, 202),
        (130, 215),
        (144, 225),
        (153, 246),
        (154, 273),
        (149, 328),
        (149, 345),
        (159, 360),
        (183, 371),
        (213, 377),
        (245, 377),
        (273, 369),
        (294, 353),
        (256, 357),
        (217, 357),
        (186, 352),
        (173, 345),
        (172, 341),
        (196, 332),
        (229, 329),
        (264, 330),
        (302, 338),
        (305, 234),
        (287, 235),
        (289, 318),
        (254, 314),
        (215, 314),
        (168, 320),
        (185, 308),
        (209, 300),
        (232, 297),
        (231, 294),
        (211, 287),
        (193, 287),
        (169, 293),
        (168, 290),
        (168, 240),
        (172, 225),
        (185, 214),
        (207, 209),
    ]
    image_center = 224
    image_diameter = 384
    profile = s3d.spline(
        [
            ((x - image_center) * diameter / image_diameter, (image_center - y) * diameter / image_diameter)
            for x, y in outline
        ],
        closed=True,
    )
    return s3d.pocket(ob, profile, depth=depth, on=s3d.local(ob, z=top))
