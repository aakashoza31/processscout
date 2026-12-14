import sand3d as s3d


def sump_cover_assembly():
    fixed_sump_cover = fixed_sump_cover_body()
    lid_carriage = lid(fixed_sump_cover, "lid_carriage", z=38.15)
    return s3d.assembly("sump_cover_assembly", fixed_sump_cover, lid_carriage)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid_carriage = s3d.at(lid_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lid_carriage, frame, kind="prismatic", range=(-6.4, 0))
    return lid_carriage


def fixed_sump_cover_body():
    sump_plate_piece = s3d.transform(sump_plate("sump_plate_piece"), z=22.27)
    lid_support_ring_piece = s3d.transform(lid_support_ring("lid_support_ring_piece"), z=3.23)
    return s3d.group("fixed_sump_cover", sump_plate_piece, lid_support_ring_piece)


def lid_carriage_body(name):
    piece = s3d.transform(sliding_lid(f"{name}_piece"), z=-15.88)
    return s3d.group(name, piece)


def sump_plate(name, diameter=774.7, thickness=31.75, bore_d=203.2):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, bore_d)
    make_edge_slots(plate, diameter, thickness)
    return plate


def make_edge_slots(plate, diameter, slot_d):
    radius = diameter / 2
    end_x = radius - slot_d
    end_circles = s3d.at(s3d.cylinder("slot_end", slot_d, slot_d), x=end_x, z=-slot_d / 2)
    other_end = s3d.transform(s3d.copy(end_circles), mirror="x")
    outward = s3d.at(s3d.box("slot_opening", slot_d, slot_d, slot_d), x=radius - slot_d / 2, z=-slot_d / 2)
    other_opening = s3d.transform(s3d.copy(outward), mirror="x")
    s3d.cut(plate, end_circles, other_end, outward, other_opening)


def lid_support_ring(name):
    ob = s3d.extrude(name, s3d.circle(228.6), 6.35, both=True)
    s3d.hole(ob, 177.8)
    return s3d.at(ob)


def sliding_lid(name):
    return s3d.at(s3d.extrude(name, s3d.circle(200.03), 31.75, both=True))
