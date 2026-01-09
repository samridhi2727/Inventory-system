from django.shortcuts import render,redirect

from django.views.generic import CreateView,ListView,UpdateView,DeleteView,DetailView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy

from .models import Article,Faq,GalleryImage,ProductCategory,SubCategory,Brand,Product,Purchase,Sales,Sales_items,Purchase_items,Expense
from .forms import ArticleForm,FaqForm,GalleryImageForm,ProductCategoryForm,SubCategoryForm,BrandForm,ProductForm,ExpenseForm,MemberForm
from app.models import Contact
from django.contrib.auth.models import User
from django.db.models import Sum,F
import datetime

from django.contrib.auth.decorators import login_required

from django.contrib.auth.mixins import LoginRequiredMixin


today = datetime.date.today()
invstr="SG/"+ str(today.day)+str(today.month)+str(today.year)+"/00"
cmonth=today.strftime('%B-%Y')

# Create your views here.

@login_required(login_url="login")

def dashboard(request):
    Y=datetime.date.today().year
    M=(datetime.date.today().month)
    C=today.strftime('%Y-%m')
    sales=Sales.objects.filter(postdate__iso_year=Y,postdate__month=M).count()
    purchase=Purchase.objects.filter(postdate__iso_year=Y,postdate__month=M).count()
    stotal=Sales_items.objects.filter().aggregate(total=Sum(F('amount')))
    mstotal=Sales_items.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    mptotal=Purchase_items.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    metotal=Expense.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    
    ptotal=Purchase_items.objects.filter().aggregate(total=Sum(F('amount')))
    etotal=Expense.objects.filter().aggregate(total=Sum(F('amount')))
    products=Product.objects.all().aggregate(total=Sum(F('current_stock')))
    ms=[]
    months=['Jan','Feb','Mar','Apr','May','June','July','Aug','Sept','Oct','Nov','Dec']
    mnums=['01','02','03','04','05','06','07','08','09','10','11','12']
    for x in mnums:
        t=Sales_items.objects.filter(postdate__iso_year=Y,postdate__month=x).aggregate(total=Sum(F('amount')))
        if (t['total']):
            ms.append(t['total'])
        else:
            ms.append(0)

    return render(request,'dashboard.html',{'mstotal':mstotal,'mptotal':mptotal,'metotal':metotal,
    'sales':sales,'purchase':purchase,'stotal':stotal,'ptotal':ptotal,'etotal':etotal,
    'products':products,'months':months,'ms':ms})

    
# inventory views
@login_required(login_url="login")
def monthlyreport(request):
    Y=datetime.date.today().year
    M=(datetime.date.today().month)
    C=today.strftime('%Y-%m')
    cm=C
    et=0
    if request.method=="POST":
        mth=request.POST["mth"]
        date=datetime.datetime.strptime(mth, '%Y-%m').date()
        Y=date.year
        M=date.month
        C=date.strftime( "%Y-%m")  # W
    stotal=Sales_items.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    ptotal=Purchase_items.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    etotal=Expense.objects.filter(postdate__iso_year=Y,postdate__month=M).aggregate(total=Sum(F('amount')))
    st=0 if stotal['total']  is None  else stotal['total']
    pt=0 if  ptotal['total']  is None   else ptotal['total']
    et=0 if  etotal['total']  is None   else etotal['total']
    net=st-(pt+et)

    return render(request,'monthlyreport.html',
    {'etotal':et,'stotal':st,'ptotal':pt,'net':net,'cmonth':C,'cm':cm})

@login_required(login_url="login")
def inventory_masters(request):
    sc=SubCategory.objects.all()
    sub=[]
    stock=[]
    for s in sc:
        sub.append(s.subcategory)
        stk=Product.objects.filter(subcategory=s.id).aggregate(total=Sum(F('current_stock')))
        st=0 if stk['total']  is None  else stk['total']
        stock.append(st)
    
    return render(request,'minventory.html',{'stock':stock,'sub':sub})


@login_required(login_url="login")
def inventory(request):
    products=Product.objects.all()
    product=""
    stotal=0
    ptotal=0
    try:
        if request.method=='POST':
            pid=request.POST.get('p')
            product=Product.objects.get(pk=pid)
            print(pid)
            stotal=Sales_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            ptotal=Purchase_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            mstotal=Sales_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            mptotal=Purchase_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            msavg=Sales_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            mpavg=Purchase_items.objects.filter(product=pid).aggregate(total=Sum(F('qty')))
            
    except Exception as e:
        print(e)
    return render(request,'inventory.html',{'product':product,'products':products, 'stotal':stotal,'ptotal':ptotal})


# Product Category views
class add_productcategory(LoginRequiredMixin,SuccessMessageMixin,CreateView):
    model=ProductCategory
    template_name='productcategory_form.html'
    form_class=ProductCategoryForm
    success_url=reverse_lazy('addproductcategory') 
    success_message="Product Category was added successfully"
    login_url= 'login'

class update_productcategory(SuccessMessageMixin,UpdateView):
    model=ProductCategory
    template_name='productcategory_form.html'
    form_class=ProductCategoryForm
    success_url=reverse_lazy('listproductcategory')
    success_message="Product Category was updated successfully"

class list_productcategory(LoginRequiredMixin,ListView):
    model=ProductCategory
    template_name='productcategories.html'
    login_url= 'login'

class delete_productcategory(SuccessMessageMixin,DeleteView):
    model=ProductCategory
    template_name='productcategory_del.html'
    success_url=reverse_lazy('listproductcategory')
    success_message="Product Category was deleted successfully"

# Expense views

class add_expense(LoginRequiredMixin,SuccessMessageMixin,CreateView):
    model=Expense
    template_name='expense_form.html'
    form_class=ExpenseForm
    success_url=reverse_lazy('addexpense') 
    success_message="Expense was added successfully"
    login_url= 'login'

class update_expense(SuccessMessageMixin,UpdateView):
    model=Expense
    template_name='expense_form.html'
    form_class=ExpenseForm
    success_url=reverse_lazy('listexpense')
    success_message="Expense was updated successfully"

class list_expense(ListView):
    model=Expense
    template_name='expense.html'

class delete_expense(SuccessMessageMixin,DeleteView):
    model=Expense
    template_name='expense_del.html'
    success_url=reverse_lazy('listexpense')
    success_message="Expense was deleted successfully"
# Sub Catgeory views

class add_subcategory(SuccessMessageMixin,CreateView):
    model=SubCategory
    template_name='subcategory_form.html'
    form_class=SubCategoryForm
    success_url=reverse_lazy('addsubcategory') 
    success_message="Sub Category was added successfully"

class update_subcategory(SuccessMessageMixin,UpdateView):
    model=SubCategory
    template_name='subcategory_form.html'
    form_class=SubCategoryForm
    success_url=reverse_lazy('listsubcategory')
    success_message="Sub Category was updated successfully"

class list_subcategory(ListView):
    model=SubCategory
    template_name='subcategories.html'

class delete_subcategory(SuccessMessageMixin,DeleteView):
    model=SubCategory
    template_name='subcategory_del.html'
    success_url=reverse_lazy('listsubcategory')
    success_message="Sub Category was deleted successfully"

# Brand Views

class add_brand(SuccessMessageMixin,CreateView):
    model=Brand
    template_name='brand_form.html'
    form_class=BrandForm
    success_url=reverse_lazy('addbrand')
    success_message="Brand was added successfully"

class update_brand(SuccessMessageMixin,UpdateView):
    model=Brand
    template_name='brand_form.html'
    form_class=BrandForm
    success_url=reverse_lazy('listbrand')
    success_message="Brand was updated successfully"

class list_brand(ListView):
    model=Brand
    template_name='brands.html'

class delete_brand(SuccessMessageMixin,DeleteView):
    model=Brand
    template_name='brand_del.html'
    success_url=reverse_lazy('listbrand')
    success_message="Brand was deleted successfully"

# Product Views

class add_product(SuccessMessageMixin,CreateView):
    model=Product
    template_name='product_form.html'
    form_class=ProductForm
    success_url=reverse_lazy('addproduct')
    success_message="Product was added successfully"
    def form_valid(self, form):
        self.object=form.save()
        self.object.current_stock=self.object.opening_stock
        return super().form_valid(form)
    

class update_product(SuccessMessageMixin,UpdateView):
    model=Product
    template_name='product_form.html'
    form_class=ProductForm
    success_url=reverse_lazy('listproduct')
    success_message="Product was updated successfully"

class list_product(ListView):
    model=Product
    template_name='products.html'

class delete_product(SuccessMessageMixin,DeleteView):
    model=Product
    template_name='product_del.html'
    success_url=reverse_lazy('listproduct')
    success_message="Product was deleted successfully"

# purchase views

# class add_purchase(SuccessMessageMixin,CreateView):
#     model=Purchase
#     template_name='purchase_form.html'
#     form_class=PurchaseForm
#     success_url=reverse_lazy('addpurchase') 
#     success_message="Purchase was added successfully"

# class update_purchase(SuccessMessageMixin,UpdateView):
#     model=Purchase
#     template_name='purchase_form.html'
#     form_class=PurchaseForm
#     success_url=reverse_lazy('listpurchase')
#     success_message="Purchase was updated successfully"

class list_purchase(ListView):
    model=Purchase
    template_name='purchaselist.html'

class list_sale(ListView):
    model=Sales
    template_name='salelist.html'

# class delete_purchase(SuccessMessageMixin,DeleteView):
#     model=Purchase
#     template_name='purchase_del.html'
#     success_url=reverse_lazy('listpurchase')
#     success_message="Purchase was deleted successfully"

# Sales
@login_required(login_url="login")
def saleitems(request,pk):
    inv=Sales.objects.get(pk=pk)
    sale_items=Sales_items.objects.filter(invoice=pk)
    return  render(request,'saleitems.html',{'saleitems':sale_items,'inv':inv})

@login_required(login_url="login")
def sale(request,pk):
    products=Product.objects.all()
    inv=Sales.objects.get(pk=pk)
    total=cgst=sgst=net=0
    sale_items=Sales_items.objects.filter(invoice=pk)
    if(sale_items):
        total=Sales_items.objects.filter(invoice=pk).aggregate(total=Sum(F('amount')))
        cgst=(total['total']*6)/100
        sgst=(total['total']*6)/100
        net=total['total']+cgst+sgst;
    try:
        if request.method=='POST' and 'addnew' in request.POST:
            a=request.POST.get('p').split(',')
            pid=a[0]
            print(pid)
            q=request.POST.get('q')
            r=request.POST.get('r')
            p = Product.objects.get(id=pid)  
            Sales_items(product=p,qty=q,rate=r,amount=float(q)*float(r),invoice=inv).save()
            sale_items=Sales_items.objects.filter(invoice=pk)
            total=Sales_items.objects.filter(invoice=pk).aggregate(total=Sum(F('amount')))
            cgst=(total['total']*6)/100
            sgst=(total['total']*6)/100
            net=total['total']+cgst+sgst

        elif request.method=='POST' and 'save' in request.POST:
                inv.mode = request.POST.get('m')
                inv.amount = total['total']
                inv.CGST=cgst
                inv.SGST=sgst
                
                inv.status = 'Completed'
                inv.save()
                for x in sale_items:
                    y=Product.objects.get(id=x.product.id)
                    y.current_stock=int(y.current_stock)-int(x.qty)
                    y.save()
                return redirect('invoice',inv.id) 
    except Exception as e:
        print(e)

    return  render(request,'sale.html',{'products':products,'saleitems':sale_items,
    'total':total,'sid':pk,'cgst':cgst,'sgst':sgst,'net':net})

# Create sale
@login_required(login_url="login")
def create_sale(request):
    obj=Sales.objects.all().last()
    if not obj:
        rid=0
    else: 
        rid=obj.pk
    invno= invstr+str(int(rid)+1)
    res=''
    status=''
    try:
        if request.method=='POST':
            name=request.POST.get('nm')
            phone_no=request.POST.get('ph')
            if name=='' or phone_no=='':
                res="Enter required Values"
                status="warning"
                return render(request,'createsale.html',{'res':res, 'status':status,'invno':invno})

            r=Sales.objects.create(customer=name,phone=phone_no,invoice_no=invno)
            return redirect('sale',r.id)
    except:
        res='oops! Something went wrong'
        status='danger'
    return render(request,'createsale.html',{'res':res, 'status':status,'invno':invno})

# delete sales
@login_required(login_url="login")
def delete_sale_item(request, id,sid):
    sid=sid
    queryset = Sales_items.objects.get(id=id)
    queryset.delete()
    return redirect('sale',sid)

@login_required(login_url="login")
def invoice(request,pk):
    sale_items=Sales_items.objects.filter(invoice=pk)
    total=Sales_items.objects.filter(invoice=pk).aggregate(total=Sum(F('amount')))
    inv=Sales.objects.get(pk=pk)
    net=float(inv.CGST)+float(inv.SGST)+float(inv.amount)
    return render(request,'invoice.html',{'invoice':inv,'sale_items':sale_items,
    'total':total,'sid':pk,'net':net})

# Purchase
@login_required(login_url="login")
def purchase(request,pk):
    products=Product.objects.all()
    inv=Purchase.objects.get(pk=pk)
    total=0
    taxamount=0
    net=0
    rate=inv.rate
    print(rate)
    purchase_items=Purchase_items.objects.filter(invoice=pk)
    if (purchase_items):
        total=Purchase_items.objects.filter(invoice=pk).aggregate(total=Sum(F('amount')))
        taxamount =total['total']*int(rate)/100
        net=taxamount+total['total']
    try:
        if request.method=='POST' and 'addnew' in request.POST:
            pid=request.POST.get('p')
            q=request.POST.get('q')
            r=request.POST.get('r')
            p = Product.objects.get(id=pid)  
            Purchase_items(product=p,qty=q,rate=r,amount=float(q)*float(r),invoice=inv).save()
            purchase_items=Purchase_items.objects.filter(invoice=pk)
            total=Purchase_items.objects.filter(invoice=pk).aggregate(total=Sum(F('amount')))
            taxamount =total['total']*int(rate)/100
            net=taxamount+total['total']


        elif request.method=='POST' and 'save' in request.POST:
                inv.mode = request.POST.get('m')
                inv.amount = total['total']
                inv.status = 'Completed'
                inv.GST = taxamount
                inv.save()
                for x in purchase_items:
                    y=Product.objects.get(id=x.product.id)
                    y.current_stock=int(y.current_stock)+int(x.qty)
                    y.save()
                return redirect('listpurchase') 
    except Exception as e:
        print(e)
    return  render(request,'purchase.html',{'products':products,
    'purchaseitems':purchase_items,'total':total,'sid':pk,'taxamount':taxamount,'net':net})

# Create purchase
@login_required(login_url="login")
def create_purchase(request):
    res=''
    status=''
    try:
        if request.method=='POST':
            name=request.POST.get('nm')
            phone_no=request.POST.get('ph')
            invno=request.POST.get('inv')
            taxrate=request.POST.get('tax')

            if name=='' or phone_no=='':
                res="Enter required Values"
                status="warning"
                return render(request,'createpurchase.html',{'res':res, 'status':status})

            r=Purchase.objects.create(supplier=name,phone=phone_no,invoice_no=invno,rate=taxrate)
            return redirect('purchase',r.id)
    except:
        res='oops! Something went wrong'
        status='danger'
    return render(request,'createpurchase.html',{'res':res, 'status':status})

# delete purchase
@login_required(login_url="login")
def delete_purchase_item(request, id,sid):
    sid=sid
    queryset = Purchase_items.objects.get(id=id)
    queryset.delete()
    return redirect('purchase',sid)


#GalleryImage views

class add_galleryimage(SuccessMessageMixin,CreateView):
    model=GalleryImage
    template_name='galleryimage_form.html'
    form_class=GalleryImageForm
    success_url=reverse_lazy('addgalleryimage') 
    success_message="Galleryimage was added successfully"

class update_galleryimage(SuccessMessageMixin,UpdateView):
    model=GalleryImage
    template_name='galleryimage_form.html'
    form_class=GalleryImageForm
    success_url=reverse_lazy('listgalleryimage')
    success_message="Galleryimage was updated successfully"

class list_galleryimage(ListView):
    model=GalleryImage
    template_name='galleryimages.html'

class delete_galleryimage(SuccessMessageMixin,DeleteView):
    model=GalleryImage
    template_name='galleryimage_del.html'
    success_url=reverse_lazy('listgalleryimage')
    success_message="Galleryimage was deleted successfully"

# list users and contacts

class list_contacts(ListView):
    model=Contact
    template_name='contacts.html'

class list_users(ListView):
    model=User
    template_name='users.html'

class add_user(SuccessMessageMixin,CreateView):
    model=User
    template_name='member_form.html'
    form_class=MemberForm
    success_url=reverse_lazy('addmember') 
    success_message="Staff Memeber was added successfully"

# article views
class add_article(SuccessMessageMixin,CreateView):
    model=Article
    template_name='article_form.html'
    form_class=ArticleForm
    success_url=reverse_lazy('addarticle') 
    success_message="Article was added successfully"

class update_article(SuccessMessageMixin,UpdateView):
    model=Article
    template_name='article_form.html'
    form_class=ArticleForm
    success_url=reverse_lazy('listarticle')
    success_message="Article was updated successfully"

class list_article(ListView):
    model=Article
    template_name='articles.html'

class delete_article(SuccessMessageMixin,DeleteView):
    model=Article
    template_name='article_del.html'
    success_url=reverse_lazy('listarticle')
    success_message="Article was deleted successfully"

# ArticleCategory views

# class add_articlecategory(SuccessMessageMixin,CreateView):
#     model=ArticleCategory
#     template_name='articlecategory_form.html'
#     form_class=ArticleCategoryForm
#     success_url=reverse_lazy('addarticlecategory') 
#     success_message="Article Category was added successfully"

# class update_articlecategory(SuccessMessageMixin,UpdateView):
#     model=ArticleCategory
#     template_name='articlecategory_form.html'
#     form_class=ArticleCategoryForm
#     success_url=reverse_lazy('listarticlecategory')
#     success_message="Article Category was updated successfully"

# class list_articlecategory(ListView):
#     model=ArticleCategory
#     template_name='articlecategories.html'

# class delete_articlecategory(SuccessMessageMixin,DeleteView):
#     model=ArticleCategory
#     template_name='articlecategory_del.html'
#     success_url=reverse_lazy('listarticlecategory')
#     success_message="Article Category was deleted successfully"


#Faq views

class add_faq(SuccessMessageMixin,CreateView):
    model=Faq
    template_name='faq_form.html'
    form_class=FaqForm
    success_url=reverse_lazy('addfaq')
    success_message="Faq was added successfully"

class update_faq(SuccessMessageMixin,UpdateView):
    model=Faq
    template_name='faq_form.html'
    form_class=FaqForm
    success_url=reverse_lazy('listfaq')
    success_message="Faq was updated successfully"

class list_faq(ListView):
    model=Faq
    template_name='faqs.html'

class delete_faq(SuccessMessageMixin,DeleteView):
    model=Faq
    template_name='faq_del.html'
    success_url=reverse_lazy('listfaq')
    success_message="Faq was deleted successfully"


