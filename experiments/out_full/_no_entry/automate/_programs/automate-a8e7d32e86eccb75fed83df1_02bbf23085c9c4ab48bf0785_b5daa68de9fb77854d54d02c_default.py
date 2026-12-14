import sand3d as s3d


def electrical_enclosure():
    part_a = part_a_body()
    part_c_body = door_leaf(part_a, "part_c_body", x=-272.95, y=-207, z=380.9)
    return s3d.assembly("electrical_enclosure", part_a, part_c_body, part_c_body=part_c_body)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    access_door = s3d.at(part_c_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", access_door, frame, kind="continuous")
    return access_door


def part_a_body():
    cabinet_shell_piece = s3d.transform(block("cabinet_shell_piece", 518.5, 508, 666.8), x=36.3, y=97, z=358.4)
    top_bottom_plate_1 = s3d.transform(block("part_a_body_top_bottom_plate_1", 638.5, 668, 25), x=36.3, y=127, z=754.3)
    access_door_2 = s3d.transform(
        block("part_a_body_access_door_2", 309.25, 15, 716.8), x=439.89, y=-329.74, z=383.4, rz=-55.23
    )
    top_bottom_plate_2 = s3d.transform(block("part_a_body_top_bottom_plate_2", 638.5, 668, 25), x=36.3, y=127, z=12.5)
    vented_panel_piece = s3d.transform(vented_panel("vented_panel"), x=36.3, y=453.5, z=380.9)
    side_panel_1 = s3d.transform(block("part_a_body_side_panel_1", 5, 658, 721.8), x=-275.45, y=122, z=380.9)
    side_panel_2 = s3d.transform(block("part_a_body_side_panel_2", 5, 658, 721.8), x=348.05, y=122, z=380.9)
    return s3d.group(
        "part_a_body",
        cabinet_shell_piece,
        top_bottom_plate_1,
        access_door_2,
        top_bottom_plate_2,
        vented_panel_piece,
        side_panel_1,
        side_panel_2,
    )


def part_c_body(name):
    piece = s3d.transform(block(f"{name}_piece", 309.25, 15, 716.8), x=-130.59, y=-83.13, rz=35.25)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def vented_panel(name, w=618.5, t=5, h=721.8):
    panel = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    s3d.hole(panel, 65, on=s3d.grid(5, 1, w / 5).move(y=-h * 0.35))
    s3d.hole(panel, 65, on=s3d.grid(5, 1, w / 5).move(y=h * 0.35))
    notch = s3d.extrude("notch", s3d.rect(w / 3, h / 18), t * 2, both=True)
    left = s3d.at(s3d.copy(notch), x=-w / 4, y=-h / 2 + h / 36)
    right = s3d.at(s3d.copy(notch), x=w / 4, y=-h / 2 + h / 36)
    panel = s3d.cut(panel, left, right)
    return s3d.at(panel, rx=90)
