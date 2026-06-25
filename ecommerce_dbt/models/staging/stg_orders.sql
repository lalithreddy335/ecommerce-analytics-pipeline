with source as (
    select * from {{ source('raw', 'OLIST_ORDERS_DATASET') }}
),

renamed as (
    select
        ORDER_ID,
        CUSTOMER_ID,
        ORDER_STATUS,
        cast(ORDER_PURCHASE_TIMESTAMP as timestamp) as order_purchased_at,
        cast(ORDER_DELIVERED_CUSTOMER_DATE as timestamp) as order_delivered_at,
        cast(ORDER_ESTIMATED_DELIVERY_DATE as timestamp) as order_estimated_delivery_at
    from source
)

select * from renamed