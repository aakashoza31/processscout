import math
import sand3d as s3d


def rotating_storage_rack():
    top_lid = top_lid_body()
    rotating_shaft = shaft(top_lid, "rotating_shaft", x=95.86, y=-28.51, z=12.03, rx=-90, ry=-1.3, rz=73.44)
    bearing_carrier = carrier(top_lid, "bearing_carrier", x=-0.36, y=-1.23, z=0.03, rz=28.44)
    spacer_carrier = spinning_carrier(rotating_shaft, "spacer_carrier", z=-6, rx=180, rz=0.76)
    retainer_carrier = spinning_carrier_(spacer_carrier, "retainer_carrier", z=4, rx=-180)
    return s3d.assembly(
        "rotating_storage_rack", top_lid, rotating_shaft, bearing_carrier, spacer_carrier, retainer_carrier
    )


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_shaft = s3d.at(rotating_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_shaft, frame, kind="continuous")
    return rotating_shaft


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_carrier = s3d.at(bearing_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bearing_carrier, frame, kind="continuous")
    return bearing_carrier


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_carrier = s3d.at(spacer_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spacer_carrier, frame, kind="continuous")
    return spacer_carrier


def spinning_carrier_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    retainer_carrier = s3d.at(retainer_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", retainer_carrier, frame, kind="continuous")
    return retainer_carrier


def top_lid_body():
    radial_bearing_1 = s3d.transform(radial_bearing("radial_bearing_1"), x=-0.36, y=-1.23, z=15.03, rz=36.39)
    top_lid_piece = s3d.transform(top_lid("top_lid"), x=-0.36, y=-1.23, z=483.15, rx=180)
    shelf_1 = s3d.transform(shelf("shelf_1"), x=65.03, y=64.16, z=236.53, rz=180)
    shelf_2 = s3d.transform(shelf("shelf_2"), x=65.03, y=64.16, z=86.53, rz=180)
    shelf_3 = s3d.transform(shelf("shelf_3"), x=-65.75, y=-66.63, z=186.53)
    alternate_shelf_1 = s3d.transform(alternate_shelf("alternate_shelf_1"), x=-65.75, y=-66.63, z=86.53)
    slotted_divider_piece = s3d.transform(slotted_divider("slotted_divider"), x=-0.36, y=-1.23, z=166.53, rz=90)
    slotted_partition_piece = s3d.transform(slotted_partition("slotted_partition"), x=-0.36, y=-1.23, z=147.12)
    fixed_base_piece = s3d.transform(fixed_base("fixed_base"), y=-0.01, z=6.03, rz=28.44)
    shelf_4 = s3d.transform(shelf("shelf_4"), x=-65.76, y=64.16, z=114.37, rz=-90)
    alternate_shelf_2 = s3d.transform(alternate_shelf("alternate_shelf_2"), x=65.04, y=-66.63, z=132.72, rz=90)
    base_plate_piece = s3d.transform(base_plate("base_plate"), x=-0.36, y=-1.23, z=16.53)
    return s3d.group(
        "top_lid_body",
        radial_bearing_1,
        top_lid_piece,
        shelf_1,
        shelf_2,
        shelf_3,
        alternate_shelf_1,
        slotted_divider_piece,
        slotted_partition_piece,
        fixed_base_piece,
        shelf_4,
        alternate_shelf_2,
        base_plate_piece,
    )


def rotating_shaft_body(name):
    piece = s3d.transform(pivot_shaft(f"{name}_piece"), z=-8, rx=90)
    return s3d.group(name, piece)


def bearing_carrier_body(name):
    piece = s3d.transform(radial_bearing(f"{name}_piece"), z=10)
    return s3d.group(name, piece)


def spacer_carrier_body(name):
    piece = s3d.transform(shaft_spacer(f"{name}_piece"), z=2)
    return s3d.group(name, piece)


def retainer_carrier_body(name):
    piece = s3d.transform(retaining_ring(f"{name}_piece"), z=-0.5, rx=90)
    return s3d.group(name, piece)


def pivot_shaft(name, shaft_d=5, collar_d=8, length=16, collar_t=1, collar_y=2.5):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    collar = shaft_collar(collar_d, collar_t, collar_y)
    return s3d.join(shaft, collar)


def shaft_collar(diameter, thickness, y):
    return s3d.at(s3d.extrude("collar", s3d.circle(diameter), thickness, both=True), y=y, rx=90)


def radial_bearing(name, shaft_d=24, bore_d=10, thickness=4, fillet_r=1):
    body = s3d.extrude(name, s3d.circle(shaft_d), thickness, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, fillet_r, edges=[f"{name}.top", f"{name}.bottom"])
    return body


def top_lid(
    name,
    diameter=250,
    height=25,
    rim=2,
    rib=7,
    web=5,
    opening=220,
    small_hole=25,
    large_hole=50,
    pitch_radius=87.5,
    track=3,
):
    part = s3d.extrude(name, s3d.circle(diameter), height, both=True)
    s3d.hole(part, diameter - 2 * rim)
    sheet = s3d.at(s3d.extrude("web", s3d.circle(diameter - rim), web), z=height / 2 - 2 * web)
    lower_opening(sheet, opening / 2, web)
    perforations(sheet, small_hole, large_hole, pitch_radius)
    s3d.join(part, sheet)
    spokes = s3d.extrude("spokes", s3d.rect(rib, diameter - rim), height, both=True)
    twin = s3d.transform(s3d.copy(spokes), rz=90)
    s3d.join(part, spokes, twin)
    brace = s3d.at(
        s3d.extrude("diagonal", s3d.rect(rib, opening / 2 + rib), web),
        x=-opening / (4 * math.sqrt(2)),
        y=-opening / (4 * math.sqrt(2)),
        z=height / 2 - 2 * web,
        rz=-45,
    )
    s3d.join(part, brace)
    curved_brace(part, large_hole * 3, web, height / 2 - 2 * web)
    cross_tracks(part, track, diameter, web)
    return part


def lower_opening(ob, radius, depth):
    profile = s3d.poly([(-radius, 0), s3d.arc(center=(0, 0), r=radius, start=180, end=360), (-radius, 0)])
    s3d.pocket(ob, profile, depth=depth, on=ob.face("top"))


def perforations(ob, small, large, radius):
    top = ob.face("top")
    s3d.hole(ob, small, on=s3d.ring(3, radius, start=90 + 45 / 2, angle=45, on=top))
    s3d.hole(ob, small, on=s3d.ring(2, large, start=90 + 45 / 2, angle=45, on=top))
    s3d.hole(ob, small, on=s3d.ring(1, large - 2 * (large / 10), start=45, on=top))
    s3d.hole(ob, large, on=s3d.ring(2, radius, start=45 / 2, angle=45, on=top))


def curved_brace(ob, inner, thickness, z):
    profile = s3d.poly([(0, 0), (inner, 0), s3d.arc(center=(0, 0), r=inner, start=0, end=-90), (0, 0)])
    curved = s3d.at(s3d.extrude("curved_brace", s3d.circle(inner + 2 * thickness), thickness), z=z)
    s3d.hole(curved, inner)
    quadrant = s3d.at(s3d.extrude("quadrant", profile, thickness), z=z)
    s3d.intersect(curved, quadrant)
    s3d.join(ob, curved)


def cross_tracks(ob, width, length, depth):
    top = s3d.bbox(ob, "+Z")
    s3d.pocket(ob, s3d.rect(width, length + width), depth=depth, on=top)
    s3d.pocket(ob, s3d.rect(length + width, width), depth=depth, on=top)


def shelf(
    name,
    radius=125,
    height=15,
    center=65.39,
    skin=2.5,
    wall=3,
    ring_d=149.62,
    big_hole=30,
    small_hole=20,
    big_pitch=74.614,
    small_pitch=37.477,
    hole_mid=32.14,
    tab_d=6,
    tab_length=20,
    tab_pitch=60,
):
    plate = quarter(name, radius, height, center, bore=small_hole)
    cavity = quarter("recess", radius - skin, height - skin, center)
    cavity = s3d.transform(cavity, z=-skin / 2)
    clip = s3d.at(
        s3d.extrude("recess limits", s3d.rect(2 * radius, 2 * radius), height * 2, both=True),
        x=center - wall - radius,
        y=center - wall - radius,
    )
    cavity = s3d.intersect(cavity, clip)
    rr = ring_d / 2
    rib = s3d.at(
        s3d.revolve("circular web", s3d.poly([(rr - wall, -height), (rr, -height), (rr, height), (rr - wall, height)])),
        x=center,
        y=center,
    )
    diagonal = s3d.at(
        s3d.extrude("diagonal web", s3d.rect(2 * radius, wall), height * 2, both=True),
        x=center - radius / 2,
        y=center - radius / 2,
        rz=45,
    )
    cavity = s3d.cut(cavity, rib)
    cavity = s3d.cut(cavity, diagonal)
    plate = s3d.cut(plate, cavity)
    plate = apertures(plate, big_hole, big_pitch, 0.2, small_hole, small_pitch, hole_mid)
    return add_barrels(plate, center, wall, height, tab_d, tab_length, tab_pitch)


def add_barrels(ob, c, w, h, d, length, pitch):
    barrel = s3d.extrude("edge barrels", s3d.circle(d), length, both=True)
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame(origin=(c + w / 2, c - pitch, h / 2 - d / 2)))
    barrels = s3d.at(barrel, on=frames, rx=90)
    side = s3d.join(barrels[0], barrels[1])
    twin = s3d.transform(s3d.copy(side), rz=-90, mirror="x")
    return s3d.join(ob, side, twin)


def quarter(name, r, h, c, bore=0):
    outline = [(c - r, c), s3d.arc(center=(c, c), r=r, start=180, end=270)]
    if bore:
        outline += [(c, c - bore / 2), s3d.arc(center=(c, c), r=bore / 2, start=270, end=180)]
    else:
        outline += [(c, c)]
    return s3d.extrude(name, s3d.poly(outline), h, both=True)


def apertures(ob, big, pitch, mid, small, small_pitch, small_mid):
    frame = s3d.Frame(origin=(mid, mid, 0)).turn(rz=-45)
    s3d.hole(ob, big, on=s3d.grid(2, 1, pitch, on=frame))
    frame = s3d.Frame(origin=(small_mid, small_mid, 0)).turn(rz=-45)
    return s3d.hole(ob, small, on=s3d.grid(2, 1, small_pitch, on=frame))


def retaining_ring(name):
    ob = s3d.extrude(name, s3d.circle(8.0), 1.0, both=True)
    s3d.hole(ob, 5.0)
    return s3d.at(ob, rx=90)


def alternate_shelf(
    name,
    radius=125,
    thickness=15,
    skin=2.5,
    wall=3,
    inner_radius=71.81,
    corner_radius=10,
    center=65.39,
    tab_length=20,
    tab_pitch=60,
):
    outline = s3d.poly(
        [
            (center - radius, center),
            s3d.arc(center=(center, center), r=radius, start=180, end=270),
            (center, center - corner_radius),
            s3d.arc(center=(center, center), r=corner_radius, start=270, end=180),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    depth = thickness - skin
    cavity = sector("underside cavities", radius - skin, center - wall, depth + thickness, -thickness * 1.5, center)
    ring_outer = s3d.at(
        s3d.cylinder("circular rib", (inner_radius + wall) * 2, thickness * 2), x=center, y=center, z=-thickness
    )
    ring_inner = s3d.at(s3d.cylinder("rib inside", inner_radius * 2, thickness * 2), x=center, y=center, z=-thickness)
    rib = s3d.cut(ring_outer, ring_inner)
    diagonal = s3d.at(
        s3d.extrude("diagonal rib", s3d.rect(radius * 2, wall), thickness * 2, both=True),
        rz=45,
        x=center - radius / 2,
        y=center - radius / 2,
    )
    cavity = s3d.cut(cavity, rib, diagonal)
    plate = s3d.cut(plate, cavity)
    return add_tabs(plate, center, wall, thickness, tab_length, tab_pitch)


def sector(name, radius, end, height, bottom, circle_center):
    disk = s3d.at(s3d.cylinder(name, radius * 2, height), x=circle_center, y=circle_center, z=bottom)
    block = s3d.at(s3d.box("quadrant limit", radius, radius, height), x=end - radius / 2, y=end - radius / 2, z=bottom)
    return s3d.intersect(disk, block)


def add_tabs(plate, center, wall, thickness, length, pitch):
    barrel = s3d.extrude("edge hinges", s3d.circle(wall * 2), length, both=True)
    frames = s3d.grid(2, 1, pitch, on=s3d.Frame((center - pitch, center + wall / 2, thickness / 2 - wall)))
    copies = s3d.at(barrel, on=frames, ry=90)
    for tab in copies:
        other = s3d.transform(s3d.copy(tab), mirror="x")
        other = s3d.transform(other, rz=-90)
        plate = s3d.join(plate, tab, other)
    return plate


def slotted_divider(name, width=250, thickness=3, height=305):
    plate = s3d.at(s3d.extrude("plate", s3d.rect(width, height), thickness, both=True), rx=90)
    face = s3d.Frame((0, -thickness / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    xs = s3d.grid(2, 1, 40).move(x=-60)
    left = s3d.at(s3d.extrude("slot", s3d.slot(25, 5), thickness * 2, both=True), on=face)
    frames = [face.move(x=x, z=z) for x in (-80, -40, 40, 80) for z in (-118, -88, -58, -28, 2, 32, 62, 92, 122)]
    cutters = s3d.at(s3d.extrude("slot", s3d.slot(25, 5), thickness * 2, both=True), on=frames)
    s3d.cut(plate, cutters)
    notch = s3d.at(s3d.extrude("notch", s3d.rect(5, 152), thickness * 2, both=True), z=height / 2 - 152 / 2)
    s3d.cut(plate, notch)
    return plate


def slotted_partition(name, w=250, t=3, h=266.19):
    panel = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    cut_slots(panel, w, h, t)
    return s3d.transform(panel, rx=90)


def cut_slots(panel, w, h, t):
    tool = s3d.extrude("slot", s3d.slot(25, 5), t + 2, both=True)
    frames = s3d.grid(4, 9, 60, 24).move(y=-5)
    tools = s3d.at(tool, on=frames)
    slit = s3d.extrude("slit", s3d.rect(5, h / 2 + 4), t + 2, both=True)
    slit = s3d.at(slit, x=0, y=-h / 4 + 2)
    s3d.cut(panel, tools, slit)


def fixed_base(
    name,
    diameter=240,
    thickness=12,
    rim=2,
    inner_diameter=196,
    hub_diameter=40,
    spoke_width=4,
    boss_diameter=25,
    boss_radius=95,
    recess_diameter=36,
    island_diameter=30,
):
    height = thickness - rim
    roof = s3d.at(s3d.extrude(name, s3d.circle(diameter), rim), z=thickness / 2 - rim)
    outer = annular_rib("rim", diameter, diameter - 2 * rim, height)
    inner = annular_rib("inner", inner_diameter, 2 * boss_radius, height)
    hub = s3d.extrude("hub", s3d.circle(hub_diameter), height)
    ribs = s3d.at(
        s3d.extrude("spoke", s3d.rect(spoke_width, boss_radius), height), y=boss_radius / 2, on=s3d.ring(4, 0)
    )
    bosses = s3d.at(s3d.extrude("boss", s3d.circle(boss_diameter), height), on=s3d.ring(4, boss_radius))
    bridge = s3d.revolve(
        "bridge",
        s3d.poly(
            [
                (inner_diameter / 2, 0),
                (diameter / 2 - rim, 0),
                (diameter / 2 - rim, height),
                (inner_diameter / 2, height),
            ]
        ),
        angle=10,
    )
    bridges = s3d.at(bridge, on=s3d.ring(4, 0, start=40))
    web = s3d.join(outer, inner, hub, ribs, bosses, bridges)
    web = s3d.at(web, z=-thickness / 2)
    roof = s3d.join(roof, web)
    roof = central_recess(roof, recess_diameter, island_diameter, spoke_width, thickness / 2)
    return roof


def annular_rib(name, outer_diameter, inner_diameter, height):
    rib = s3d.extrude(name, s3d.circle(outer_diameter), height)
    return s3d.hole(rib, inner_diameter)


def central_recess(part, diameter, island, depth, top):
    tool = annular_rib("groove", diameter, island, depth)
    return s3d.cut(part, s3d.at(tool, z=top - depth))


def shaft_spacer(name):
    ob = s3d.extrude(name, s3d.circle(10.0), 4.0, both=True)
    s3d.hole(ob, 3.0)
    return s3d.at(ob)


def base_plate(
    name,
    diameter=250,
    thickness=25,
    recess_d=246,
    web_t=2,
    web_z=0.5,
    hub_d=30,
    hub_bore=25,
    hub_depth=4,
    pilot_d=5,
    slot_length=28,
    slot_width=3.5,
    inner_radius=40,
    outer_radius=85,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, recess_d)
    web = s3d.at(s3d.extrude("web", s3d.circle(recess_d), web_t), z=web_z)
    s3d.hole(web, pilot_d)
    slots(web, slot_length, slot_width, inner_radius)
    slots(web, slot_length, slot_width, outer_radius)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_depth), z=web_z - hub_depth)
    s3d.hole(hub, hub_bore)
    s3d.join(plate, web, hub)
    return plate


def slots(ob, length, width, radius):
    s3d.pocket(ob, s3d.slot(length, width), on=s3d.ring(4, radius, on=ob.face("top")))
