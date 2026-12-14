import sand3d as s3d
import math


def pivoting_handle_mechanism():
    part_c = part_c_body()
    crank_arm = arm(part_c, "crank_arm", x=-37.78, y=0.98, z=39.67, rx=-12.45, ry=49.2, rz=-16.46)
    return s3d.assembly("pivoting_handle_mechanism", part_c, crank_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_arm = s3d.at(crank_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_arm, frame, kind="continuous")
    return crank_arm


def part_c_body():
    cross_pin = s3d.transform(cross_pin_part("part_c_cross_pin"), x=-35.14, y=0.97, z=41.86, rx=0, ry=-39.65, rz=-0.19)
    support_housing = s3d.transform(
        support_housing_part("part_c_support_housing"), x=-0.01, y=-0.02, z=62.45, rx=-91.78, ry=-39.65, rz=-0.19
    )
    return s3d.group("part_c_body", cross_pin, support_housing)


def crank_arm_body(name):
    crank_arm_piece = s3d.transform(crank_handle(f"{name}_piece"), x=17.82, y=15, z=-3.95, rx=0, ry=-90, rz=-90)
    return s3d.group(name, crank_arm_piece)


def crank_handle(name, thickness=7.89, reach=43.18, height=37.73, bore_d=2.54, knob_d=17.81, tip_d=6.35):
    knob = (reach / 2 - knob_d / 2, height / 2 - knob_d / 2)
    tip = (-17.82, -15.0)
    outline = handle_outline(knob, knob_d / 2, tip, tip_d / 2)
    body = s3d.extrude(name, outline, thickness, both=True)
    body = handle_bore(body, bore_d, tip)
    return s3d.at(body, rx=90, rz=90)


def handle_outline(knob, radius, tip, tip_radius):
    return s3d.poly(
        [
            (-2.0, 2.7),
            s3d.arc(center=knob, r=radius, start=150, end=-70),
            (2.7, -2.7),
            s3d.arc(center=tip, r=tip_radius, start=-50, end=-230),
        ]
    )


def handle_bore(body, diameter, centre):
    return s3d.hole(body, diameter, on=centre)


def cross_pin_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.29), 6.86, both=True), ry=90)


def support_housing_part(name, w=73.53, d=66.75, h=102.23, end_r=5.08, edge_r=3.175, shoulder_r=6.35):
    body = housing_outline(name, w, d, h, edge_r, shoulder_r)
    s3d.fillet(body, end_r, edges="top bottom")
    body = s3d.at(body, rx=90, rz=90)
    s3d.hole(body, 2.29, on=s3d.Frame((0, -6.58, 0.67), normal=(1, 0, 0)))
    return body


def housing_outline(name, w, d, h, r, relief_r):
    back = -d / 2
    front = d / 2
    low = -h / 2
    top_step = 35.8
    lower_step = -38.05
    upper_c = 27.59
    lower_c = 27.12
    upper_lip = 18.07
    lower_lip = 17.6
    profile = s3d.poly(
        [
            (back, low + r),
            (back, 47.06),
            s3d.arc(center=(back + r, 47.06), r=r, start=180, end=90),
            (upper_lip, 47.89 + r),
            s3d.arc(center=(upper_lip, 47.89), r=r, start=90, end=0),
            (upper_c - relief_r, top_step + relief_r),
            s3d.arc(center=(upper_c, top_step + relief_r), r=relief_r, start=180, end=270),
            (front - r, top_step),
            s3d.arc(center=(front - r, top_step - r), r=r, start=90, end=0),
            (front, lower_step + r),
            s3d.arc(center=(front - r, lower_step + r), r=r, start=0, end=-90),
            (lower_c, lower_step),
            s3d.arc(center=(lower_c, lower_step - relief_r), r=relief_r, start=90, end=180),
            (lower_lip + r, low + r),
            s3d.arc(center=(lower_lip, low + r), r=r, start=0, end=-90),
            (back + r, low),
            s3d.arc(center=(back + r, low + r), r=r, start=270, end=180),
        ]
    )
    return s3d.extrude(name, profile, w, both=True)
