import math
import sand3d as s3d


def pivoting_lever():
    fixed_support = fixed_support_body()
    operating_lever = lever(fixed_support, "operating_lever", x=-68.04, y=-3.49, z=205.03, rx=-90)
    return s3d.assembly("pivoting_lever", fixed_support, operating_lever)


def lever(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    operating_lever = s3d.at(operating_lever_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", operating_lever, frame, kind="continuous")
    return operating_lever


def fixed_support_body():
    square_bar_1 = square_bar("square_bar_1")
    square_bar_1 = s3d.transform(square_bar_1, x=-68.04, y=0.01, z=75.03, rx=0, ry=0, rz=0)
    gusseted_pivot_bracket_piece = gusseted_pivot_bracket("gusseted_pivot_bracket")
    gusseted_pivot_bracket_piece = s3d.transform(
        gusseted_pivot_bracket_piece, x=-68.04, y=0.01, z=182.53, rx=0, ry=0, rz=0
    )
    return s3d.group("fixed_support", square_bar_1, gusseted_pivot_bracket_piece)


def operating_lever_body(name):
    clevis_hub_piece = clevis_hub(f"{name}_clevis_hub")
    clevis_hub_piece = s3d.transform(clevis_hub_piece, x=15.91, y=15.91, z=3.5, rx=90, ry=0, rz=-45)
    square_bar_piece = square_bar(f"{name}_square_bar")
    square_bar_piece = s3d.transform(square_bar_piece, x=91.92, y=91.92, z=3.5, rx=90, ry=0, rz=-45)
    return s3d.group(name, clevis_hub_piece, square_bar_piece)


def square_bar(name):
    return s3d.extrude(name, s3d.rect(15.0, 15.0), 150.0, both=True)


def clevis_hub(
    name,
    width=20,
    depth=20,
    height=65,
    hole_d=6.75,
    pitch=13.75,
    shoulder_z=12.35,
    floor_intercept=-4,
    floor_angle=67.5,
):
    radius = width / 2
    axis_z = height / 2 - radius
    stem_h = axis_z + height / 2
    stem = s3d.at(s3d.extrude(name, s3d.rect(width, depth), stem_h, both=True), z=(axis_z - height / 2) / 2)
    crown = s3d.at(s3d.extrude("crown", s3d.circle(width), depth, both=True), rx=90, z=axis_z)
    stem = s3d.join(stem, crown)
    stem = clevis_slot(stem, width, depth, height, 2 * pitch - depth, shoulder_z, floor_intercept, floor_angle)
    return transverse_bore(stem, hole_d, axis_z)


def clevis_slot(ob, width, depth, height, gap, shoulder_z, intercept, angle):
    slope = math.tan(math.radians(angle))
    knee_x = (shoulder_z - intercept) / slope
    profile = s3d.poly(
        [
            (-width / 2, intercept - width / 2 * slope),
            (knee_x, shoulder_z),
            (width / 2, shoulder_z),
            (width / 2, height),
            (-width / 2, height),
        ]
    )
    tool = s3d.at(s3d.extrude("slot", profile, gap, both=True), rx=90)
    return s3d.cut(ob, tool)


def transverse_bore(ob, diameter, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, z), normal=(0, 1, 0)))


def gusseted_pivot_bracket(name, width=20, depth=20, height=65, bore_d=7, plate_t=7, gusset_top=12.35, foot_t=5):
    bottom = -height / 2
    pivot_z = height / 2 - width / 2
    outline = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, pivot_z),
            s3d.arc(center=(0, pivot_z), r=width / 2, start=0, end=180),
        ]
    )
    bracket = s3d.extrude(name, outline, plate_t, both=True)
    bracket = s3d.at(bracket, rx=90)
    bracket = pivot_bore(bracket, bore_d, pivot_z)
    bracket = add_gusset(bracket, width, depth, bottom, gusset_top, foot_t, plate_t)
    return bracket


def pivot_bore(bracket, diameter, pivot_z):
    return s3d.hole(bracket, diameter, on=s3d.Frame((0, 0, pivot_z), normal=(0, 1, 0)))


def add_gusset(bracket, width, depth, bottom, top, foot_t, plate_t):
    outline = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, bottom + foot_t),
            (-width / 2 + plate_t / 2, top),
            (-width / 2, top),
        ]
    )
    gusset = s3d.at(s3d.extrude("gusset", outline, depth, both=True), rx=90)
    return s3d.join(bracket, gusset)
