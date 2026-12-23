# --------------INHERITANCE--------------
# 1. SINGLE INHERITANCE
# Base Class (Parent Class / Superclass)
#              |
#              |
# Derived Class (Child Class / Subclass)


# 2. MULTILEVEL INHERITANCE
# Base Class (Parent Class / Superclass)
#              |
#              |
# Derived Class (Child Class / Subclass)
#              |
#              |
# Derived Class (Child Class / Subclass)


# 3. HIERARCHICAL INHERITANCE
#          Base Class (Parent Class / Superclass)
#                       |
#          +------------+------------+
#          |            |            |
#     Child Class   Child Class   Child Class
#     (Subclass)    (Subclass)    (Subclass)


# 4. HYBRID INHERITANCE
#          Base Class (Parent Class / Superclass)
#                       |
#              +--------+--------+
#              |                 |
#         Child Class       Child Class
#         (Subclass)        (Subclass)
#              |                 |
#              +--------+--------+
#                       |
#                 Derived Class
#                  (Subclass)


# 5. MULTIPLE INHERITANCE
#       Base Class A          Base Class B
#       (Parent Class)        (Parent Class)
#              |                    |
#              +---------+----------+
#                        |
#                  Derived Class
#                   (Subclass)

# **1. Parent class (Base)**

# The class whose attributes and methods are reused. Written once, shared by every child.

# ### **2. Child class (Derived)**

# Written as `class Child(Parent):`.

# It gets everything from the parent and can add more.

# ### **3. Method overriding**

# A child defines a method with the same name as the parent's. The child's version wins.

# ### **4. MRO (Method Resolution Order)**

# Python searches the object, then its class, then the parents in a fixed order, and stops at the first match.
