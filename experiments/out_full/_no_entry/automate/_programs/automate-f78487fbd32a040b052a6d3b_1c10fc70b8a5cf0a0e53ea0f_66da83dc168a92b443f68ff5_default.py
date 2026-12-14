import sand3d as s3d


def adjustable_wall_mount():
    fixed_panel = fixed_panel_body()
    moving_carriage = carriage(fixed_panel, "moving_carriage", x=-183.49, y=-20.47, z=635.02, ry=90)
    return s3d.assembly("adjustable_wall_mount", fixed_panel, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-146.7, 818.5))
    return moving_carriage


def fixed_panel_body():
    mounting_plate_piece = mounting_plate("fixed_panel_piece")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=-0.02, y=76.05, z=635.02)
    return s3d.group("fixed_panel", mounting_plate_piece)


def moving_carriage_body(name):
    support_bracket_piece = support_bracket(f"{name}_piece")
    support_bracket_piece = s3d.transform(support_bracket_piece, x=-56.89, y=-4.78, z=-152.4, ry=-90)
    return s3d.group(name, support_bracket_piece)


def mounting_plate(name):
    return s3d.extrude(name, s3d.rect(1270.0, 50.8), 1270.0, both=True)


def support_bracket(name, w=304.8, d=152.4, h=355.6, t=25.4, lip_h=38.1, foot_step=70.55):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, 2 * t),
            (0, 2 * t),
            (0, 2 * t + lip_h),
            (-t, 2 * t + lip_h),
            (-t, t),
            (w / 2 - t, t),
            (w / 2 - t, -h / 2 + t),
            (-w / 2 + t, -h / 2 + t),
            (-w / 2 + t, h / 2 - t),
            (0, h / 2 - t),
            (0, h / 2),
            (-w / 2, h / 2),
        ]
    )
    bracket = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    return relieve_feet(bracket, w, d, h, lip_h, foot_step)


def relieve_feet(bracket, w, d, h, setback, step_height):
    tool = s3d.extrude("foot_relief", s3d.rect(w, setback), step_height)
    tool = s3d.at(tool, y=-d / 2 + setback / 2, z=-h / 2)
    return s3d.cut(bracket, tool)
