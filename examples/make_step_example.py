"""Writes examples/thin_cup.step: a 50 x 50 x 30 mm cup with 0.4 mm walls (needs cadquery-ocp)."""
import os

from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.gp import gp_Pnt
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer

outer = BRepPrimAPI_MakeBox(50, 50, 30).Shape()
inner = BRepPrimAPI_MakeBox(gp_Pnt(0.4, 0.4, 0.4), 49.2, 49.2, 40).Shape()
w = STEPControl_Writer()
w.Transfer(BRepAlgoAPI_Cut(outer, inner).Shape(), STEPControl_AsIs)
w.Write(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thin_cup.step"))
