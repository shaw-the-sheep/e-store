from flask import Blueprint, render_template, flash, request, redirect
from .form import ShopItemsForm
from .models import Product, Customer
from . import db
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

admin = Blueprint('admin', __name__)

@admin.route('/admin')
@login_required
def admin_page():
    if current_user.id == 1:
        return render_template('admin_page.html')
    return render_template('404.html')

@admin.route('/add-item', methods=['GET', 'POST'])
@login_required
def add_item():
    form = ShopItemsForm()
    if current_user.id == 1:
        if form.validate_on_submit():
            product_name = form.product_name.data
            current_price = form.current_price.data
            previous_price = form.previous_price.data
            in_stock = form.in_stock.data
            flash_sale = form.flash_sale.data
            details = form.details.data
            category = form.category.data

            file = form.product_picture.data

            file_name = secure_filename(file.filename)
            file_path = f'./frontend/static/media/{file_name}'

            file.save(file_path)

            new_shop_item = Product()

            new_shop_item.product_name = product_name
            new_shop_item.current_price = current_price
            new_shop_item.previous_price = previous_price
            new_shop_item.in_stock = in_stock
            new_shop_item.flash_sale = flash_sale
            new_shop_item.details = details
            new_shop_item.category = category

            new_shop_item.product_picture = file_name

            try:
                db.session.add(new_shop_item)
                db.session.commit()
                flash('Item Added Successfully')
            except Exception as e:
                print(e)
                flash('Item Not Added')

        return render_template('add_item.html', form=form)
    return render_template('404.html')


@admin.route('/shop')
@login_required
def shop():
    if current_user.id == 1:
        items = Product.query.order_by(Product.product_name).all()
        return render_template('shop.html', items=items)
    return render_template('404.html')

@admin.route('/search', methods=['GET', 'POST'])
@login_required
def search():
    if current_user.id == 1:
        if request.method == 'POST':
            search_query = request.form.get('q')
            print(search_query)
            items = Product.query.filter(Product.product_name.ilike(f'%{search_query}%')).all()
            return render_template('shop.html', items=items)

        return render_template('shop.html')

    return render_template('404.html')

@admin.route('/update-item/<int:item_id>', methods=['GET', 'POST'])
@login_required
def update_item(item_id):
    if current_user.id == 1:
        form = ShopItemsForm()

        item_to_update = Product.query.get(item_id)

        form.product_name.data = item_to_update.product_name
        form.previous_price.data = item_to_update.previous_price
        form.current_price.data = item_to_update.current_price
        form.details.data = item_to_update.details
        form.in_stock.data = item_to_update.in_stock
        form.flash_sale.data = item_to_update.flash_sale


        if form.validate_on_submit():
            product_name = form.product_name.data
            current_price = form.current_price.data
            previous_price = form.previous_price.data
            in_stock = form.in_stock.data
            flash_sale = form.flash_sale.data
            details = form.details.data

            file = form.product_picture.data

            file_name = secure_filename(file.filename)
            file_path = f'./frontend/static/media/{file_name}'

            file.save(file_path)

            try:
                Product.query.filter_by(id=item_id).update(dict(product_name=product_name,
                                                               current_price=current_price,
                                                               previous_price=previous_price,
                                                               in_stock=in_stock,
                                                               flash_sale=flash_sale,
                                                               product_picture=file_name,
                                                               details=details))
                db.session.commit()
                flash('Item Updated Successfully')
                return redirect('/shop')
            except Exception as e:
                print(e)
                flash('Item Not Updated')

        return render_template('update_item.html', form=form)
    return render_template('404.html')


@admin.route('/delete-item/<int:item_id>')
@login_required
def delete_item(item_id):
    if current_user.id == 1:
        try:
            item_to_delete = Product.query.get(item_id)
            db.session.delete(item_to_delete)
            db.session.commit()
            flash('One Item deleted')
            return redirect('/shop')
        except Exception as e:
            print('Item not deleted', e)
            flash('Item not deleted!!')
        return redirect('/shop')

    return render_template('404.html')


@admin.route('/customers')
@login_required
def display_customers():
    if current_user.id == 1:
        customers = Customer.query.all()
        return render_template('customers.html', customers=customers)
    return render_template('404.html')

@admin.route('/change-status/<int:customer_id>')
@login_required
def change_status(customer_id):
    if current_user.id == 1:
        customer = Customer.query.get(customer_id)
        if customer.is_admin:
            customer.is_admin = False
        else:
            customer.is_admin = True
        db.session.commit()
        return redirect('/customers')
    return render_template('404.html')
