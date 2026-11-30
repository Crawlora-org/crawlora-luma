require "json"
require "net/http"
require "uri"

module Crawlora
  module Luma
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"luma-calendar": {"bodyParam": null, "bodyRequired": false, "id": "luma-calendar", "method": "GET", "params": [{"description": "Public Luma calendar slug, such as philosophy", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "philosophy"}], "path": "/luma/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-calendar-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-calendar-events", "method": "GET", "params": [{"description": "Calendar API id from luma-place-calendars", "in": "query", "name": "calendar_api_id", "required": true, "type": "string", "x-example": "cal-dGP82mVkrg1FRmr"}, {"default": "future", "description": "Calendar event period", "enum": ["future", "past", "specific"], "in": "query", "name": "period", "type": "string"}, {"description": "RFC3339 start time; required for period=specific", "format": "date-time", "in": "query", "name": "after", "type": "string"}, {"description": "RFC3339 end time; required for period=specific", "format": "date-time", "in": "query", "name": "before", "type": "string"}, {"default": 20, "description": "Page size; 0 returns all entries in the selected period", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/calendar-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "calendar_api_id", "required": true, "type": "string"}, {"enum": ["future", "past", "specific"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "before", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-categories": {"bodyParam": null, "bodyRequired": false, "id": "luma-categories", "method": "GET", "params": [], "path": "/luma/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "luma-category": {"bodyParam": null, "bodyRequired": false, "id": "luma-category", "method": "GET", "params": [{"description": "Luma category slug", "enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "tech"}], "path": "/luma/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-category-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-category-events", "method": "GET", "params": [{"description": "Luma category slug", "enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "tech"}, {"description": "Luma event search text", "in": "query", "name": "query", "type": "string"}, {"default": 25, "description": "Page size; Luma returns at most 50 entries", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}, {"description": "Optional latitude used by Luma's nearby category feed", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "type": "number"}, {"description": "Optional longitude used by Luma's nearby category feed", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "type": "number"}], "path": "/luma/category-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["family", "books", "games", "tech", "food", "ai", "running", "arts", "climate", "fitness", "wellness", "crypto"], "in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}, {"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-discover": {"bodyParam": null, "bodyRequired": false, "id": "luma-discover", "method": "GET", "params": [{"description": "Latitude of the point to discover around", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "required": true, "type": "number", "x-example": 40.7128}, {"description": "Longitude of the point to discover around", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "required": true, "type": "number", "x-example": -74.006}], "path": "/luma/discover", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-event": {"bodyParam": null, "bodyRequired": false, "id": "luma-event", "method": "GET", "params": [{"description": "Public Luma event id returned by an event feed", "in": "query", "name": "event_api_id", "required": true, "type": "string", "x-example": "evt-Haahe4AP6d6qVEg"}], "path": "/luma/event", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_api_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place": {"bodyParam": null, "bodyRequired": false, "id": "luma-place", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nyc"}], "path": "/luma/place", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place-calendars": {"bodyParam": null, "bodyRequired": false, "id": "luma-place-calendars", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "nyc"}], "path": "/luma/place-calendars", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-place-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-place-events", "method": "GET", "params": [{"description": "Luma place page slug", "in": "query", "name": "place_slug", "required": true, "type": "string", "x-example": "nyc"}, {"description": "Luma event search text", "in": "query", "name": "query", "type": "string"}, {"default": 25, "description": "Page size; Luma returns at most 50 entries", "in": "query", "minimum": 0, "name": "pagination_limit", "type": "integer"}, {"description": "Opaque cursor returned by Luma", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/place-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-places": {"bodyParam": null, "bodyRequired": false, "id": "luma-places", "method": "GET", "params": [{"description": "Latitude to order places by distance; requires longitude", "in": "query", "maximum": 90, "minimum": -90, "name": "latitude", "type": "number", "x-example": 40.7128}, {"description": "Longitude to order places by distance; requires latitude", "in": "query", "maximum": 180, "minimum": -180, "name": "longitude", "type": "number", "x-example": -74.006}], "path": "/luma/places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}], "security": ["ApiKeyAuth"]}, "luma-user": {"bodyParam": null, "bodyRequired": false, "id": "luma-user", "method": "GET", "params": [{"description": "User api id (usr-...) from a host, featured guest or user_api_id, or a username", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "usr-xXuJUE648gOLmZs"}], "path": "/luma/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "luma-user-events": {"bodyParam": null, "bodyRequired": false, "id": "luma-user-events", "method": "GET", "params": [{"description": "User api id (usr-...) from a host or user_api_id", "in": "query", "name": "user", "required": true, "type": "string", "x-example": "usr-xXuJUE648gOLmZs"}, {"description": "Which hosted events to list", "enum": ["future", "past"], "in": "query", "name": "period", "type": "string", "x-example": "past"}, {"description": "Events per page, 1 to 50", "in": "query", "maximum": 50, "minimum": 1, "name": "pagination_limit", "type": "integer", "x-example": 20}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "pagination_cursor", "type": "string"}], "path": "/luma/user-events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user", "required": true, "type": "string"}, {"enum": ["future", "past"], "in": "query", "name": "period", "type": "string"}, {"in": "query", "name": "pagination_limit", "type": "integer"}, {"in": "query", "name": "pagination_cursor", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["luma-calendar", "luma-calendar-events", "luma-categories", "luma-category", "luma-category-events", "luma-discover", "luma-event", "luma-place", "luma-place-calendars", "luma-place-events", "luma-places", "luma-user", "luma-user-events"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-luma-ruby/0.3.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-calendar', params, response_type: response_type)
      end
      define_method('calendar_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-calendar-events', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-category', params, response_type: response_type)
      end
      define_method('category_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-category-events', params, response_type: response_type)
      end
      define_method('discover') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-discover', params, response_type: response_type)
      end
      define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-event', params, response_type: response_type)
      end
      define_method('place') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-place', params, response_type: response_type)
      end
      define_method('place_calendars') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-place-calendars', params, response_type: response_type)
      end
      define_method('place_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-place-events', params, response_type: response_type)
      end
      define_method('places') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-places', params, response_type: response_type)
      end
      define_method('user') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-user', params, response_type: response_type)
      end
      define_method('user_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('luma-user-events', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
