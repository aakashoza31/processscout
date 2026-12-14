import sand3d as s3d


def hinged_platform():
    platform = platform_body()
    swinging_panel = hatch(platform, "swinging_panel", x=3936.96, y=948.65, z=4851.44, ry=-90)
    return s3d.assembly("hinged_platform", platform, swinging_panel)


def hatch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    swinging_panel = s3d.at(swinging_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", swinging_panel, frame, kind="continuous")
    return swinging_panel


def platform_body():
    base_platform_piece = base_platform("base_platform")
    base_platform_piece = s3d.transform(base_platform_piece, x=-0.04, y=1456.65, z=2425.74, rx=0, ry=0, rz=0)
    return s3d.group("platform", base_platform_piece)


def swinging_panel_body(name):
    piece = hinged_panel(f"{name}_piece")
    piece = s3d.transform(piece, x=-137.38, y=-2409.16, z=0, rx=0, ry=90, rz=86.28)
    return s3d.group(name, piece)


def base_platform(name, width=9779, depth=4826, height=4851.4):
    t = 25.4
    wall_t = 38.1
    wall_w = 1900
    base = s3d.extrude(name, s3d.rect(width, depth), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    wall_h = height - t
    wall = s3d.extrude("upright", s3d.rect(wall_w, wall_t), wall_h, both=True)
    wall = s3d.at(wall, x=width / 2 - wall_w / 2, y=-489, z=-height / 2 + t + wall_h / 2)
    return s3d.join(base, wall)


def hinged_panel(name):
    return s3d.extrude(name, s3d.rect(1905.0, 38.1), 4826.0, both=True)
