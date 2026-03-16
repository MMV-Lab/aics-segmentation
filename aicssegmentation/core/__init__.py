"""aicssegmentation.core — image processing primitives.

Public re-exports allow callers to do::

    from aicssegmentation.core import intensity_normalization, filament_3d_wrapper
"""

from .hessian import absolute_3d_hessian_eigenvalues, compute_3d_hessian_matrix
from .MO_threshold import MO, MO_high_level, MO_low_level
from .output_utils import generate_segmentation_contour, output_hook, save_segmentation
from .pre_processing_utils import (
    edge_preserving_smoothing_3d,
    image_smoothing_gaussian_3d,
    image_smoothing_gaussian_slice_by_slice,
    intensity_normalization,
    suggest_normalization_param,
)
from .seg_dot import dot_2d_slice_by_slice_wrapper, dot_3d_wrapper
from .utils import (
    absolute_eigenvaluesh,
    cell_local_adaptive_threshold,
    divide_nonzero,
    get_3dseed_from_mid_frame,
    get_middle_frame,
    get_seed_for_objects,
    histogram_otsu,
    hole_filling,
    peak_local_max_wrapper,
    prune_z_slices,
    remove_hot_pixel,
    remove_index_object,
    segmentation_intersection,
    segmentation_union,
    segmentation_xor,
    size_filter,
    sortbyabs,
    topology_preserving_thinning,
    watershed_wrapper,
)
from .vessel import (
    filament_2d_wrapper,
    filament_3d_wrapper,
    vesselness2D,
    vesselness2D_single_slice,
    vesselness3D,
    vesselnessSliceBySlice,
)

__all__ = [
    # hessian
    "absolute_3d_hessian_eigenvalues",
    "compute_3d_hessian_matrix",
    # MO threshold
    "MO",
    "MO_high_level",
    "MO_low_level",
    # output
    "generate_segmentation_contour",
    "output_hook",
    "save_segmentation",
    # pre-processing
    "edge_preserving_smoothing_3d",
    "image_smoothing_gaussian_3d",
    "image_smoothing_gaussian_slice_by_slice",
    "intensity_normalization",
    "suggest_normalization_param",
    # spot / dot filters
    "dot_2d_slice_by_slice_wrapper",
    "dot_3d_wrapper",
    # utilities
    "absolute_eigenvaluesh",
    "cell_local_adaptive_threshold",
    "divide_nonzero",
    "get_3dseed_from_mid_frame",
    "get_middle_frame",
    "get_seed_for_objects",
    "histogram_otsu",
    "hole_filling",
    "peak_local_max_wrapper",
    "prune_z_slices",
    "remove_hot_pixel",
    "remove_index_object",
    "segmentation_intersection",
    "segmentation_union",
    "segmentation_xor",
    "size_filter",
    "sortbyabs",
    "topology_preserving_thinning",
    "watershed_wrapper",
    # vessel / filament filters
    "filament_2d_wrapper",
    "filament_3d_wrapper",
    "vesselness2D",
    "vesselness2D_single_slice",
    "vesselness3D",
    "vesselnessSliceBySlice",
]
