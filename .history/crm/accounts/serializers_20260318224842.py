from rest_framework import serializers
from django.contrib.auth.models import User

from .models import (
    Zone,
    Tree,
    Branch,
    ChildBranch,
    Fruit
)


# ==================================
# AUTH SERIALIZERS
# ==================================

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


# ==================================
# ZONE SERIALIZER
# ==================================

class ZoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zone
        fields = "__all__"


# ==================================
# TREE SERIALIZER
# ==================================

from rest_framework import serializers
from .models import Zone, Tree, Branch, ChildBranch, Fruit


class TreeSerializer(serializers.ModelSerializer):

    zone_name = serializers.CharField(source="zone.name", read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Tree
        fields = [
            "id",
            "tree_number",
            "planted_date",
            "image",
            "zone",
            "zone_name",
            "category",
            "category_name",
        ]


# ==================================
# BRANCH SERIALIZER
# ==================================

class BranchSerializer(serializers.ModelSerializer):

    tree_number = serializers.IntegerField(source="tree.tree_number", read_only=True)
    fruit_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Branch
        fields = "__all__"


# ==================================
# CHILD BRANCH SERIALIZER
# ==================================

class ChildBranchSerializer(serializers.ModelSerializer):

    branch_number = serializers.IntegerField(source="branch.branch_number", read_only=True)
    fruit_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = ChildBranch
        fields = "__all__"


# ==================================
# FRUIT SERIALIZER
# ==================================

class FruitSerializer(serializers.ModelSerializer):

    tree_number = serializers.IntegerField(
        source="child_branch.branch.tree.tree_number",
        read_only=True
    )

    branch_number = serializers.IntegerField(
        source="child_branch.branch.branch_number",
        read_only=True
    )

    child_branch_number = serializers.IntegerField(
        source="child_branch.child_number",
        read_only=True
    )

    is_ready = serializers.SerializerMethodField()

    class Meta:
        model = Fruit
        fields = "__all__"

    def get_is_ready(self, obj):
        return obj.is_ready_for_harvest()



# ===============================
# DASHBOARD SERIALIZERS (NEW)
# ===============================

class FruitNestedSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(
        source="get_harvest_status_display",
        read_only=True
    )

    class Meta:
        model = Fruit
        fields = [
            "id",
            "fruit_number",
            "harvest_status",
            "status_display",
            "ripening_date",
        ]


class ChildBranchNestedSerializer(serializers.ModelSerializer):
    fruits = FruitNestedSerializer(many=True, read_only=True)

    class Meta:
        model = ChildBranch
        fields = [
            "id",
            "child_number",
            "grafting_date",
            "fruits"
        ]


class BranchNestedSerializer(serializers.ModelSerializer):
    child_branches = ChildBranchNestedSerializer(many=True, read_only=True)
    fruit_total = serializers.IntegerField(source="fruit_count", read_only=True)

    class Meta:
        model = Branch
        fields = [
            "id",
            "branch_number",
            "grafting_date",
            "fruit_total",
            "child_branches"
        ]


class TreeNestedSerializer(serializers.ModelSerializer):
    branches = BranchNestedSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Tree
        fields = [
            "id",
            "tree_number",
            "planted_date",
            "image",
            "category_name",
            "branches"
        ]


class ZoneNestedSerializer(serializers.ModelSerializer):
    trees = TreeNestedSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Zone
        fields = [
            "id",
            "name",
            "category_name",
            "trees"
        ]