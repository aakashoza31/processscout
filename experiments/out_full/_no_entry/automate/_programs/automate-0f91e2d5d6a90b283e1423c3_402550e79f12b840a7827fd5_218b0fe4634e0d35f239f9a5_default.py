import math
import sand3d as s3d


def folding_stand_leg():
    fixed_leg = fixed_leg_body()
    folding_leg = leg(fixed_leg, "folding_leg", x=0.04, y=22.66, z=25.01)
    return s3d.assembly("folding_stand_leg", fixed_leg, folding_leg)


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_leg = s3d.at(folding_leg_body(name), on=frame)
    s3d.joint(f"{name}_spin", folding_leg, frame, kind="continuous")
    return folding_leg


def fixed_leg_body():
    stand_leg_1 = s3d.transform(stand_leg("stand_leg_1"), x=0.7, y=-0.03, z=12.51, rx=180, ry=0, rz=180)
    return s3d.group("fixed_leg", stand_leg_1)


def folding_leg_body(name):
    piece = s3d.transform(stand_leg(f"{name}_piece"), x=-0.66, y=-22.69, z=-12.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def stand_leg(
    name,
    w=6.52,
    length=54.62,
    height=25,
    thickness=2.6,
    hinge_x=0.66,
    hinge_y=22.69,
    clearance=5.8,
    barrel_d=5.2,
    pin_d=2,
    pitch=12.65,
    knuckle_h=5.65,
    lower_z=-5.95,
    bend=20,
    tip_drop=1.7,
):
    radius = thickness / 2
    left = hinge_x - thickness
    bottom = -length / 2 + radius
    tip_x = -w / 2 + radius
    tip_y = length / 2 - tip_drop
    a = math.radians(bend)
    outline = s3d.poly(
        [
            (left, bottom),
            (left, hinge_y),
            (tip_x - radius * math.cos(a), tip_y - radius * math.sin(a)),
            s3d.arc(center=(tip_x, tip_y), r=radius, start=180 + bend, end=90 + bend),
            (tip_x + radius / 2, length / 2),
            (hinge_x, hinge_y),
            (hinge_x, bottom),
            s3d.arc(center=(hinge_x - radius, bottom), r=radius, start=0, end=-180),
        ]
    )
    web = s3d.extrude(name, outline, height, both=True)
    web = hinge_bore(web, clearance, hinge_x, hinge_y)
    lower_center = lower_z + knuckle_h / 2
    frames = s3d.along([(0, 0, lower_center), (0, 0, lower_center + pitch)], count=2)
    knuckle = s3d.extrude("knuckle_web", outline, knuckle_h, both=True)
    barrel = s3d.at(s3d.extrude("barrel", s3d.circle(barrel_d), knuckle_h, both=True), x=hinge_x, y=hinge_y)
    knuckle = s3d.join(knuckle, barrel)
    knuckles = s3d.at(knuckle, on=frames)
    web = s3d.join(web, knuckles)
    return hinge_bore(web, pin_d, hinge_x, hinge_y)


def hinge_bore(ob, d, x, y):
    return s3d.hole(ob, d, on=(x, y))
