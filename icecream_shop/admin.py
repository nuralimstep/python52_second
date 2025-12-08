from django.contrib import admin

from icecream_shop.models import Person, Child, Shop, Icecream

class ShopAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'get_icecream', )
    filter_horizontal = ('icecream',)

    def get_icecream(self, obj):
        return ', '.join([f'{icecream.taste}' for icecream in obj.icecream.all()])

    get_icecream.short_description = 'Icecream'

class IceAdmin(admin.ModelAdmin):
    list_display = ('taste', 'status', 'get_shops')

    def get_shops(self, obj):
        return ", ".join([f"{shop.name} ({shop.address})" for shop in obj.shops.all()])

    get_shops.short_description = "Shops"


class ChildInline(admin.TabularInline):
    model = Child
    extra = 1

class PersonAdmin(admin.ModelAdmin):
    list_display = ('name', 'l_name', 'get_children', 'phone')
    inlines = [ChildInline]

    def get_children(self, obj):
        return ", ".join([child.name for child in obj.children.all()])
    get_children.short_description = 'Children'


class ChildAdmin(admin.ModelAdmin):
    list_display = ('name', 'l_name', 'age', 'parent')

admin.site.register(Person, PersonAdmin)
admin.site.register(Child, ChildAdmin)
admin.site.register(Shop, ShopAdmin)
admin.site.register(Icecream, IceAdmin)



