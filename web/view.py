from flask import Blueprint, render_template, flash, request, redirect, jsonify
from flask_login import login_required, current_user
from .form import ShopItemsForm
from .models import Product, Cart
from . import db

view = Blueprint('view', __name__)


@view.route('/')
def home():
    items = Product.query.filter_by(flash_sale=True).order_by(Product.category).all()
    return render_template('base.html', items=items)

@view.route('/about')
def about():
    return render_template('about.html')


@view.route('/contact')
def contact():
    return render_template('contact.html')


@view.route('/services')
def services():
    return render_template('services.html')

@view.route('/add-to-cart/<int:item_id>')
@login_required
def add_to_cart(item_id):
    item_to_add = Product.query.get(item_id)
    item_exists = Cart.query.filter_by(product_link=item_id).first()
    if item_exists:
        try:
            item_exists.quantity = item_exists.quantity + 1
            db.session.commit()
            flash(f' Quantity of { item_exists.product.product_name } has been updated')
            return redirect(request.referrer)
        except Exception as e:
            print('Quantity not Updated', e)
            flash(f'Quantity of { item_exists.product.product_name } not updated')
            return redirect(request.referrer)

    new_cart_item = Cart()
    new_cart_item.quantity = 1
    new_cart_item.product_link = item_to_add.id

    try:
        db.session.add(new_cart_item)
        db.session.commit()
        flash(f'{new_cart_item.product.product_name} added to cart')
    except Exception as e:
        print('Item not added to cart', e)
        flash(f'{new_cart_item.product.product_name} has not been added to cart')

    return redirect(request.referrer)


@view.route('/cart/<int:customer_id>')
@login_required
def show_cart(customer_id):
    cart = Cart.query.filter_by(customer_link=customer_id).all()
    amount = 0
    for item in cart:
        amount += item.product.current_price * item.quantity

    return render_template('cart.html', cart=cart, amount=amount, total=amount + 200)

@view.route('/removecart/<int:item_id>')
@login_required
def remove_cart(item_id):
    cart_item = Cart.query.get(item_id)
    db.session.delete(cart_item)
    db.session.commit()

    return redirect(request.referrer)

@view.route('/pluscart')
@login_required 
def plus_cart():
    cart_id = request.args.get('cart_id')
    cart_item = Cart.query.get(cart_id)
    cart_item.quantity = cart_item.quantity + 1
    db.session.commit()

    amount = 0

    cart = Cart.query.filter_by(customer_link=current_user.id).all()

    for item in cart:
        amount += item.product.current_price * item.quantity

    data = {
        'quantity': cart_item.quantity,
        'amount': amount
    }

    return jsonify(data)


@view.route('/minuscart')
@login_required 
def minus_cart():
    if request.method == 'GET':
        cart_id = request.args.get('cart_id')
        cart_item = Cart.query.get(cart_id)
        cart_item.quantity = cart_item.quantity - 1
        db.session.commit()

        amount = 0

        cart = Cart.query.filter_by(customer_link=current_user.id).all()

        for item in cart:
            amount += item.product.current_price * item.quantity

        data = {
            'quantity': cart_item.quantity,
            'amount': amount
        }

        return jsonify(data)
    
