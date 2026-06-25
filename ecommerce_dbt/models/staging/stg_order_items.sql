with source as (
    select * from {{ source('raw', 'OLIST_ORDER_ITEMS_DATASET') }}
),

renamed as (
    select
        ORDER_ID,
        PRODUCT_ID,
        SELLER_ID,
        PRICE,
        FREIGHT_VALUE
    from source
)

select * from renamed