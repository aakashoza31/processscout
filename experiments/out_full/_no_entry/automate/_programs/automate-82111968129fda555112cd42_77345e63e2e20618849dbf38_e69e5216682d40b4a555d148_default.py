import math
import sand3d as s3d


def twin_roller_clamp():
    part_b = part_b_body()
    roller_carriage = carriage(part_b, "roller_carriage", x=0.01, y=-2.13, z=83.79, rx=-90, ry=0.61)
    return s3d.assembly("twin_roller_clamp", part_b, roller_carriage, roller_carriage=roller_carriage)


def carriage(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(roller_carriage_body(f"{stem}"), on=frame)
    s3d.joint(f"{stem}_spin", role, frame, kind="continuous")
    return role


def part_b_body():
    mounting_bracket_piece = s3d.transform(mounting_bracket("mounting_bracket"), x=0.04, y=2.87, z=86.29, ry=0.61)
    support_plate_1 = s3d.transform(support_plate("support_plate_1"), x=4.6, y=-9.01, z=45.15, ry=0.61)
    support_plate_2 = s3d.transform(support_plate("support_plate_2"), x=-5.4, y=-9.01, z=45.25, ry=0.61)
    axle_pin_piece = s3d.transform(axle_pin("axle_pin"), x=0.01, y=14.87, z=83.79)
    spacer_bushing_piece = s3d.transform(spacer_bushing("spacer_bushing"), x=0.01, y=34.07, z=83.79)
    return s3d.group(
        "part_b_body", mounting_bracket_piece, support_plate_1, support_plate_2, axle_pin_piece, spacer_bushing_piece
    )


def roller_carriage_body(name):
    roller_bushing_1 = s3d.transform(roller_bushing(f"{name}_roller_bushing_1"), x=0, y=0, z=25, rx=90, rz=-0.67)
    roller_1 = s3d.transform(roller(f"{name}_roller_1"), x=-0.2, y=-17.5, z=25, rx=90, rz=-0.67)
    roller_2 = s3d.transform(roller(f"{name}_roller_2"), x=0.2, y=17.5, z=25, rx=90, rz=179.33)
    roller_bushing_2 = s3d.transform(roller_bushing(f"{name}_roller_bushing_2"), x=0, y=0, z=6, rx=90, rz=-0.67)
    return s3d.group(name, roller_bushing_1, roller_1, roller_2, roller_bushing_2)


def roller_bushing(name, length=12, outside_d=18, bore_d=8, relief_d=22, relief_offset=17.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(outside_d), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
    s3d.hole(body, relief_d, on=s3d.Frame((0, 0, -relief_offset), normal=(0, 1, 0)))
    s3d.hole(body, relief_d, on=s3d.Frame((0, 0, relief_offset), normal=(0, 1, 0)))
    return body


def mounting_bracket(name, w=22, d=26, h=62, web_t=8, crown_r=3, lug_w=12, lip_t=7, root_t=5, hole_d=8, pilot_d=1.84):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - crown_r),
            s3d.arc(center=(w / 2 - crown_r, h / 2 - crown_r), r=crown_r, start=0, end=90),
            (-w / 2 + crown_r, h / 2),
            s3d.arc(center=(-w / 2 + crown_r, h / 2 - crown_r), r=crown_r, start=90, end=180),
        ]
    )
    web = s3d.at(s3d.extrude(name, outline, web_t), rx=90, y=-d / 2 + web_t)
    bracket = add_lug(web, lug_w, d, web_t, h, root_t, lip_t)
    rear = s3d.bbox(bracket, "-Y")
    s3d.hole(bracket, pilot_d, on=rear.move(y=h / 2 - 2 * web_t), depth=web_t)
    s3d.hole(bracket, hole_d, on=rear.move(y=-root_t / 2), depth=web_t)
    return bracket


def add_lug(web, width, depth, thickness, height, root, lip):
    reach = depth - thickness
    root_lug = s3d.at(s3d.extrude("root", s3d.rect(width, reach), root), y=depth / 2 - reach / 2, z=height / 2 - root)
    tip_length = depth / 2 - (-depth / 2 + 2 * thickness)
    tip = s3d.at(
        s3d.extrude("lip", s3d.rect(width, tip_length), lip - root), y=depth / 2 - tip_length / 2, z=height / 2 - lip
    )
    return s3d.join(web, root_lug, tip)


def support_plate(
    name,
    thickness=4,
    width=77.76,
    height=90.18,
    radius=5,
    step_y=-1.12,
    arm_top=10.09,
    arm_bottom=0.09,
    lower_center=-5.23,
    upper_center=-12.29,
):
    top = height / 2
    right = width / 2
    left_center = -right + radius
    low = -top + radius
    high = top - radius
    angle = math.degrees(math.atan2(high - low, upper_center - left_center))
    normal = 90 - angle
    tangent_y = lower_center + radius * math.cos(math.radians(normal))
    tangent_z = low - radius * math.sin(math.radians(normal))
    inner_y = tangent_y + (arm_bottom - tangent_z) * math.tan(math.radians(normal))
    outline = plate_outline(
        top,
        right,
        radius,
        step_y,
        arm_top,
        arm_bottom,
        lower_center,
        upper_center,
        left_center,
        low,
        high,
        normal,
        inner_y,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(plate, ry=90)


def plate_outline(
    top, right, radius, step_y, arm_top, arm_bottom, lower_center, upper_center, left_center, low, high, normal, inner_y
):
    return s3d.poly(
        [
            (-top, step_y),
            (-arm_top, step_y),
            (-arm_top, right),
            (-(arm_bottom + radius), right),
            s3d.arc(center=(-(arm_bottom + radius), right - radius), r=radius, start=90, end=0),
            (-arm_bottom, inner_y),
            s3d.arc(center=(-low, lower_center), r=radius, start=90 - normal, end=0),
            (top, left_center),
            s3d.arc(center=(-low, left_center), r=radius, start=0, end=-90 - normal),
            s3d.arc(center=(-high, upper_center), r=radius, start=-90 - normal, end=-180),
            (-top, step_y),
        ]
    )


def axle_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 50.0, both=True), rx=90)


def roller(name, length=50, diameter=22, bore_d=9, relief_length=10, relief_depth=2):
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y"))
    relief = s3d.at(
        s3d.box("relief", diameter * 0.75, relief_length, relief_depth), y=-12, z=diameter / 2 - relief_depth / 2
    )
    s3d.cut(body, relief)
    return body


def spacer_bushing(name):
    ob = s3d.extrude(name, s3d.circle(12.0), 10.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob, rx=90)
