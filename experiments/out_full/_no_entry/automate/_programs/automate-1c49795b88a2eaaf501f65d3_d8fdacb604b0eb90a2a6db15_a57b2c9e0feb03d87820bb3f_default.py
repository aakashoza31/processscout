import sand3d as s3d


def storage_cabinet():
    cabinet_shell = cabinet_shell_body()
    swinging_door = door_leaf(cabinet_shell, "swinging_door", x=3.28, y=-28.52, z=31.8)
    return s3d.assembly("storage_cabinet", cabinet_shell, swinging_door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_door = s3d.at(swinging_door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_door, frame, kind="continuous")
    return swinging_door


def cabinet_shell_body():
    cabinet_base = s3d.transform(block("cabinet_base_piece", 76.2, 165.1, 19.05), x=-25.3, y=47.67, z=95.3, rx=90)
    cabinet_side = s3d.transform(block("cabinet_side_piece", 19.05, 127, 76.2), x=-53.88, y=0.05, z=95.3, rx=90)
    front_panel_piece = s3d.transform(front_panel("front_panel_piece"), x=-25.3, y=0.05, z=22.27, rx=90)
    rear_panel_piece = s3d.transform(block("rear_panel_piece", 76.2, 19.05, 76.2), x=-25.3, y=0.05, z=168.32, rx=90)
    cabinet_top = s3d.transform(block("cabinet_top_piece", 76.2, 177.8, 19.05), x=-25.3, y=-47.58, z=88.95, rx=90)
    return s3d.group("cabinet_shell", cabinet_base, cabinet_side, front_panel_piece, rear_panel_piece, cabinet_top)


def swinging_door_body(name):
    piece = s3d.transform(cabinet_door(f"{name}_piece"), x=23.4, y=16.39, z=63.5, rx=90, rz=-54.99)
    return s3d.group(name, piece)


def cabinet_door(name, width=19.05, length=127, height=76.2):
    radius = width
    half_width = width / 2
    half_height = height / 2
    section = s3d.poly(
        [
            (-half_width, -half_height + radius),
            (-half_width, half_height),
            s3d.arc(center=(-half_width, half_height - radius), r=radius, start=90, end=0),
            (half_width, -half_height),
            s3d.arc(center=(half_width, -half_height + radius), r=radius, start=270, end=180),
        ]
    )
    ob = s3d.extrude(name, section, length, both=True)
    return s3d.at(ob, rx=90)


def block(name, sx=76.2, sy=165.1, sz=19.05):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def front_panel(name, width=76.2, thickness=19.05, height=76.2, bore_d=25.4):
    panel = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    panel = s3d.at(panel, rx=90)
    s3d.hole(panel, bore_d, on=s3d.bbox(panel, "+Y"))
    return panel
