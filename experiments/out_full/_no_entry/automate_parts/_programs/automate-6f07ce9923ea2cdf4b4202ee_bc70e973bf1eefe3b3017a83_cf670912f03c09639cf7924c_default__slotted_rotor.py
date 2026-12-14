import math

import sand3d as s3d


def slotted_rotor_alone():
    b0 = slotted_rotor_body()
    return s3d.assembly("slotted_rotor_alone", b0)


def slotted_rotor_body():
    return s3d.group(
        "slotted_rotor_body",
        s3d.transform(slotted_rotor("slotted_rotor"), x=0, y=0, z=2, rx=0, ry=0, rz=0),
    )


def slotted_rotor(name, outer_d=125, t=4, slot_d=15, slot_r=40, bore_d=6.5):
    plate = s3d.extrude(name, s3d.circle(outer_d), t, both=True)
    s3d.hole(plate, bore_d)
    radial_tool = s3d.extrude("radial_slot", s3d.slot(60, slot_d), t + 2, both=True)
    radial_tools = s3d.at(radial_tool, on=s3d.ring(2, 50))
    s3d.cut(plate, radial_tools)
    arc_path = s3d.arc(r=slot_r, start=35, end=145)
    arc_band = s3d.stroke(arc_path, slot_d)
    arc_tool = s3d.extrude("arc_slot", arc_band, t + 2, both=True)
    arc_tools = s3d.at(arc_tool, on=s3d.ring(2, 0, start=0, angle=180))
    s3d.cut(plate, arc_tools)
    return plate
