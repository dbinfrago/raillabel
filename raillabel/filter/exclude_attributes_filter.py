# Copyright DB InfraGO AG and contributors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID

from raillabel.format import Bbox, Cuboid, Poly2d, Poly3d, Scene, Seg3d

from ._filter_abc import _AnnotationLevelFilter


@dataclass
class ExcludeAttributesFilter(_AnnotationLevelFilter):
    """Filter out all annotations in the scene, that do have matching attributes.

    If an attribute has None as the value, all annotations are included, that do not have this
    attribute. If the value is anything other than None, all annotations are included that do not
    have the attribute or where the value does not match.
    """

    attributes: dict[str, bool | float | str | list | None]

    def passes_filter(
        self, _: UUID, annotation: Bbox | Cuboid | Poly2d | Poly3d | Seg3d, __: Scene
    ) -> bool:
        """Assess if an annotation passes this filter.

        For each (required_attribute_name, required_attribute_value) in the filter:
        - First, check if the annotation contains the required attribute name.
        - If required_attribute_value is None, only presence of the key is required.
        - Otherwise, the annotation's attribute value must exactly match
           the required_attribute_value to pass the filter.
        """
        for required_attribute_name, required_attribute_value in self.attributes.items():
            if required_attribute_value is None:
                if required_attribute_name in annotation.attributes:
                    return False

            elif (
                required_attribute_name in annotation.attributes
                and required_attribute_value == annotation.attributes[required_attribute_name]
            ):
                return False

        return True
