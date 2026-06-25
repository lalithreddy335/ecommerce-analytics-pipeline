with orders as (
    select * from {{ ref('stg_orders') }}
),

customers as (
    select * from {{ ref('stg_customers') }}
),

order_items as (
    select
        ORDER_ID,
        sum(PRICE) as total_price,
        sum(FREIGHT_VALUE) as total_freight,
        count(*) as total_items
    from {{ ref('stg_order_items') }}
    group by ORDER_ID
),

payments as (
    select
        ORDER_ID,
        sum(PAYMENT_VALUE) as total_payment
    from {{ ref('stg_payments') }}
    group by ORDER_ID
)

select
    o.ORDER_ID,
    o.CUSTOMER_ID,
    c.CUSTOMER_CITY,
    c.CUSTOMER_STATE,
    o.ORDER_STATUS,
    o.order_purchased_at,
    o.order_delivered_at,
    oi.total_items,
    oi.total_price,
    oi.total_freight,
    p.total_payment
from orders o
left join customers c on o.CUSTOMER_ID = c.CUSTOMER_ID
left join order_items oi on o.ORDER_ID = oi.ORDER_ID
left join payments p on o.ORDER_ID = p.ORDER_ID