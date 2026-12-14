import sand3d as s3d


def storage_cabinet():
    door_panel = door_panel_body()
    cabinet_carcass = shelving_unit(door_panel, "cabinet_carcass", x=587.47, y=407.55, z=1700, rx=-90)
    return s3d.assembly("storage_cabinet", door_panel, cabinet_carcass)


def shelving_unit(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shelving_carcass = s3d.at(cabinet_carcass_body(f"{name}_shelving_carcass"), on=frame)
    s3d.joint(f"{name}_slide", shelving_carcass, frame, kind="prismatic", range=(-341.5, 341.5))
    return shelving_carcass


def door_panel_body():
    sliding_door_piece = sliding_door("sliding_door")
    sliding_door_piece = s3d.transform(sliding_door_piece, x=537.47, y=-642.45, z=850, rz=90)
    return s3d.group("door_panel", sliding_door_piece)


def cabinet_carcass_body(name):
    cabinet_carcass_piece = shelving_carcass(f"{name}_piece")
    cabinet_carcass_piece = s3d.transform(cabinet_carcass_piece, x=-635, y=837.5, z=-407.57, rx=-90, rz=180)
    return s3d.group(name, cabinet_carcass_piece)


def sliding_door(name):
    return s3d.extrude(name, s3d.rect(2100.0, 100.0), 1700.0, both=True)


def shelving_carcass(
    name,
    w=1080,
    d=3415.14,
    h=1725,
    t=20,
    plinth=200,
    bay=640,
    end=130,
    shelf_low=-420.12,
    shelf_mid=42.75,
    rail_z=648.95,
    rail_x=15.32,
    rail_d=54.5,
    platform_h=170,
):
    base = panel(name, w, d, plinth, 0, 0, -h / 2 + plinth / 2)
    top = panel("top", w, d, t, 0, 0, h / 2 - t / 2)
    back = panel("back", 25, d, h, w / 2 - 25 / 2, 0, 0)
    left = panel("end", w, t, h, 0, -d / 2 + t / 2, 0)
    right = panel("end", w, end, h, 0, d / 2 - end / 2, 0)
    divider = panel("divider", w, t, h - plinth - t, 0, -d / 2 + bay, (plinth - t) / 2)
    divider2 = panel("divider", w, t, h - plinth - t, 0, -d / 2 + 2 * bay + t / 2, (plinth - t) / 2)
    base = s3d.join(base, top, back, left, right, divider, divider2)
    for height in (shelf_low, shelf_mid):
        shelf = panel("shelf", w, 2 * bay + t, t, 0, -d / 2 + bay + t / 2, height)
        base = s3d.join(base, shelf)
    rail = s3d.extrude("rail", s3d.circle(rail_d), bay - t, both=True)
    rail = s3d.at(rail, rx=90, on=s3d.grid(1, 2, 0, bay), x=rail_x, y=-d / 2 + bay, z=rail_z)
    platform = panel(
        "platform",
        w - 100,
        d - 2 * bay - end - 60,
        platform_h,
        -5,
        (2 * bay - end) / 2,
        -h / 2 + plinth + platform_h / 2,
    )
    return s3d.join(base, platform, rail)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)
