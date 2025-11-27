import os
import streamlit as st
import streamlit.components.v1 as components

# 개발 / 배포 모드 자동감지
_RELEASE = True

# 컴포넌트 경로
parent_dir = os.path.dirname(os.path.abspath(__file__))
build_dir = os.path.join(parent_dir, "frontend", "build")

if _RELEASE:
    drag_canvas_component = components.declare_component(
        "drag_canvas",
        path=build_dir
    )
else:
    drag_canvas_component = components.declare_component(
        "drag_canvas",
        url="http://localhost:3000"
    )


def drag_canvas(equipments, area_w, area_h, key="dragcanvas"):
    """
    React 드래그 캔버스와 통신하는 함수.
    {label, x, y, w, h, weight, rot} 리스트를 전달하면
    React에서 drag된 위치를 다시 반환함.
    """
    return drag_canvas_component(
        equipments=equipments,
        area_w=area_w,
        area_h=area_h,
        key=key
    )
