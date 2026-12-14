import sand3d as s3d


def slotted_guide():
    guide_rail = guide_rail_body()
    lower_pivot_pin = spinning_pivot_pin(guide_rail, "lower_pivot_pin", row=1)
    upper_pivot_pin = spinning_pivot_pin(guide_rail, "upper_pivot_pin", row=3)
    lower_inner_pivot_pin = spinning_pivot_pin(guide_rail, "lower_inner_pivot_pin")
    upper_inner_pivot_pin = spinning_pivot_pin(guide_rail, "upper_inner_pivot_pin", row=2)
    return s3d.assembly(
        "slotted_guide", guide_rail, lower_pivot_pin, upper_pivot_pin, lower_inner_pivot_pin, upper_inner_pivot_pin
    )


def spinning_pivot_pin(parent, name, row=0):
    frame = s3d.local(parent, -0.03, -0.01, 119.99 + 150 * row, -90, 0, 0)
    pivot_pin = s3d.at(pivot_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pivot_pin, frame, kind="continuous")
    return pivot_pin


def guide_rail_body():
    slotted_rail_1 = s3d.transform(
        slotted_rail("guide_rail_slotted_rail_1"), x=-0.03, y=19.99, z=344.99, rx=180, ry=0, rz=0
    )
    slotted_rail_2 = s3d.transform(
        slotted_rail("guide_rail_slotted_rail_2"), x=-0.03, y=-20.01, z=344.99, rx=0, ry=0, rz=0
    )
    return s3d.group("guide_rail", slotted_rail_1, slotted_rail_2)


def pivot_pin_body(name):
    piece = pivot_pin(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 40.0, both=True))


def slotted_rail(name, w=20, d=40, length=690):
    rail = s3d.extrude(name, s3d.rect(w, d), length, both=True)
    bore = s3d.cylinder("bore", 5, w)
    bore = s3d.at(bore, rx=90, y=10)
    s3d.hole(rail, 5, depth=w, on=[(0, 10, -225), (0, 10, -75), (0, 10, 75), (0, 10, 225)])
    s3d.cut(
        rail,
        s3d.at(s3d.extrude("end_slot", s3d.rect(8, 20), 10), z=340),
        s3d.at(s3d.extrude("end_slot", s3d.rect(8, 20), 10), z=-350),
    )
    return rail
