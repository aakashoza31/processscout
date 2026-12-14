import sand3d as s3d


def display_shelving():
    part_d = part_d_body()
    display_panel_mount = display_screen(part_d, "display_panel_mount", x=211, y=124.96, z=374.04, ry=90)
    shelf_mount = shelf_assembly(display_panel_mount, "shelf_mount", x=-480, y=35, z=1000, rz=90)
    post_mount = shelf_support(display_panel_mount, "post_mount", x=-1130, y=18, z=780, rz=90)
    rail_mount = shelf_rail(shelf_mount, "rail_mount", x=-402, y=-222, rx=180, rz=-136.43)
    return s3d.assembly("display_shelving", part_d, display_panel_mount, shelf_mount, post_mount, rail_mount)


def display_screen(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    display_panel_mount = s3d.at(display_panel_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", display_panel_mount, frame, kind="continuous")
    return display_panel_mount


def shelf_assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelf_mount = s3d.at(shelf_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", shelf_mount, frame, kind="continuous")
    return shelf_mount


def shelf_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    post_mount = s3d.at(post_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", post_mount, frame, kind="continuous")
    return post_mount


def shelf_rail(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail_mount = s3d.at(rail_mount_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rail_mount, frame, kind="continuous")
    return rail_mount


def part_d_body():
    cubby = cubby_shelf("part_d_body_cubby_shelf")
    cubby = s3d.transform(cubby, x=0, y=224.96, z=1160.04)
    return s3d.group("part_d_body", cubby)


def display_panel_mount_body(name):
    piece = block(f"{name}_piece", sx=2000, sy=300, sz=1200)
    piece = s3d.transform(piece, x=-600, y=150, z=0, ry=90)
    return s3d.group(name, piece)


def shelf_mount_body(name):
    shelf_piece = block(f"{name}_shelf", sx=2000, sy=550, sz=22)
    shelf_piece = s3d.transform(shelf_piece, x=-310, y=-211, z=-1000, rx=0, ry=90, rz=90)
    side_piece = block(f"{name}_side_panel", sx=4, sy=70, sz=200)
    side_piece = s3d.transform(side_piece, x=0, y=-100, z=2, rx=0, ry=90, rz=90)
    return s3d.group(name, shelf_piece, side_piece)


def post_mount_body(name):
    piece = block(f"{name}_piece", sx=25, sy=25, sz=400)
    piece = s3d.transform(piece, x=0, y=-200, z=8.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def rail_mount_body(name):
    piece = block(f"{name}_piece", sx=40, sy=8, sz=618)
    piece = s3d.transform(piece, x=-4, y=-309, z=20, rx=0, ry=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def cubby_shelf(
    name,
    width=2478,
    depth=400,
    height=2320,
    wall=19,
    shelf=22,
    plinth=70,
    narrow=403,
    bay=660,
    lower_clear=282,
    side_clear=400,
    upper_clear=330,
):
    low = -height / 2
    inner_left = -width / 2 + wall
    divider_x = inner_left + narrow + wall / 2
    bottom_z = low + plinth + lower_clear
    upper_z = bottom_z + 3 * (side_clear + shelf)
    middle_z = upper_z + shelf + upper_clear
    body = panel(name, wall, depth, height, -(width - wall) / 2, low)
    twin = s3d.transform(s3d.copy(body), mirror="x")
    base = panel("plinth", width, depth, plinth, 0, low)
    cap = panel("cap", width, depth, wall, 0, height / 2 - wall)
    bottom = panel("lower shelf", width - 2 * wall, depth, shelf, 0, bottom_z)
    upper = panel("upper shelf", width - 2 * wall, depth, shelf, 0, upper_z)
    middle = panel("middle shelf", width - 2 * wall, depth, shelf, 0, middle_z)
    spine = panel("spine", wall, depth, height / 2 - wall - (bottom_z + shelf), divider_x, bottom_z + shelf)
    ledge = panel("side shelf", narrow, depth, shelf, inner_left + narrow / 2, bottom_z + side_clear + shelf)
    ledge2 = s3d.transform(s3d.copy(ledge), z=side_clear + shelf)
    frames = s3d.grid(2, 1, bay + wall).move(x=divider_x + 1.5 * (bay + wall))
    top_dividers = s3d.at(
        s3d.extrude("top dividers", s3d.rect(wall, depth), height / 2 - wall - (upper_z + shelf)),
        on=frames,
        z=upper_z + shelf,
    )
    bottom_frames = s3d.grid(3, 1, bay + wall).move(x=divider_x + bay + wall)
    feet = s3d.at(
        s3d.extrude("bottom dividers", s3d.rect(wall, depth), lower_clear - shelf),
        on=bottom_frames,
        z=low + plinth + shelf,
    )
    return s3d.join(body, twin, base, cap, bottom, upper, middle, spine, ledge, ledge2, top_dividers, feet)


def panel(name, width, depth, height, x, z):
    return s3d.at(s3d.extrude(name, s3d.rect(width, depth), height), x=x, z=z)
