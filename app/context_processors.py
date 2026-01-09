from core.models import ProductCategory,SubCategory,Brand

def categories(requests):
    return{"categories":ProductCategory.objects.all()}
def subcategories(requests):
    return{"subcategories":SubCategory.objects.all()}
def brand(requests):
    return{"brand":Brand.objects.all()}