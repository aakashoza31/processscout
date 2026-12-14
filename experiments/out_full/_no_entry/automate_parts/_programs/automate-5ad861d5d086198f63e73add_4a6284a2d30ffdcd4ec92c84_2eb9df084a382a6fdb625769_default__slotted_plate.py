import math

import sand3d as s3d


def slotted_plate_alone():
    b0 = slotted_plate_body()
    return s3d.assembly("slotted_plate_alone", b0)


def slotted_plate_body():
    return s3d.group(
        "slotted_plate_body",
        s3d.transform(slotted_plate("slotted_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def slotted_plate(
    name, w=80, d=80, h=20, thickness=2, post=8, post_pitch=15, bore=3.3, fixing=9.3, slot_width=10
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=slot_width / 2), thickness), z=-h / 2)
    s3d.hole(plate, fixing, on=s3d.grid(2, 2, w - post_pitch, d - post_pitch))
    plate = plate_openings(plate, w, d, h, thickness, post_pitch, slot_width)
    foot = s3d.extrude(
        "post_foot", s3d.rect(post + 2 * thickness, post + 2 * thickness), thickness, taper=45
    )
    stem = s3d.at(s3d.extrude("post", s3d.rect(post, post), h - 2 * thickness), z=thickness)
    s3d.join(foot, stem)
    s3d.join(plate, s3d.at(foot, on=s3d.grid(2, 1, post_pitch), z=-h / 2 + thickness))
    s3d.hole(plate, bore, on=s3d.grid(2, 1, post_pitch))
    return plate


def plate_openings(plate, w, d, h, t, pitch, slot_width):
    slot_tool = s3d.extrude(
        "side_slot", s3d.slot(d - 2 * pitch - slot_width / 2, slot_width), 2 * t, both=True
    )
    slot_tool = s3d.at(slot_tool, rz=90, z=-h / 2 + t / 2)
    s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(2, 1, w - 2 * pitch), z=-h / 2 + t / 2, rz=90))
    window = s3d.extrude("window", s3d.rect(pitch, pitch), 2 * t, both=True)
    s3d.cut(
        plate,
        s3d.at(
            window, on=s3d.grid(1, 2, 0, d / 2 - slot_width / 2 - t / 2 - t / 4), z=-h / 2 + t / 2
        ),
    )
    end_slot = s3d.extrude(
        "end_slot", s3d.rect(w - 2 * pitch - slot_width - 3 * t, 2 * t), 2 * t, both=True
    )
    s3d.cut(plate, s3d.at(end_slot, on=s3d.grid(1, 2, 0, d - slot_width - 3 * t), z=-h / 2 + t / 2))
    return plate
